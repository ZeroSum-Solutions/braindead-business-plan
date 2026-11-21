# Scorecard: verify-20261120T172541Z-e152

Run finished 2026-11-20T18:50:42Z UTC on `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`. Rubric SHA-256 `66ca5aef32858102`.

**0 of 100** (pass mark 98). Hard gates green: 0 of 9. Open BLOCK findings: 75. Result: **NOT PASSED**.

Failed rows: A1, A2, A3, A4, B1, B2, B3, B4, B5, C1, C2, C3, C4, D1, D2, D3, D4, D5, D6, D7, D8, E1, E2, E3, E4, F1, F2, G1, G2, H1, H2, I1, I2, I3, I4, J1, K1.

Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.

| ID | Pts | Got | Status | Judge | Observed | Blocker |
|---|---|---|---|---|---|---|
| A1 | 2 | 0 | fail | CMD | ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (docto… | CODE gate: the stored prompt is not the canonical CODE review request for every covered file |
| A2 | 3 | 0 | fail | CMD | ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok ev… | CODE gate: the stored session has supplemental instructions after the review began |
| A3 | 3 | 0 | fail | CMD | FAIL every run folder under O has manifest.json (25 run folders, 12 manifests; none in ['07-outputs/acceptance-01/learning/checks', '07-outputs/acceptance-01/product/cap… | every run folder under O has manifest.json: 25 run folders, 12 manifests; none in ['07-outputs/acceptance-01/learning/checks', '07-outputs/acceptance-01/product/capture'… |
| A4 | 2 | 0 | fail | FILE | ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing or the wrong type []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-o… | every asset and output media file is indexed (excluding explicit metadata): 1080 not indexed: ['07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png', '07-outp… |
| B1 | 3 | 0 | fail | CMD | FAIL an independent code and configuration scan finds no publish API, scope or mail send (643 files; 03-pipelines/script/lanes.py (social publish API: Graph write or unr… | an independent code and configuration scan finds no publish API, scope or mail send: 643 files; 03-pipelines/script/lanes.py (social publish API: Graph write or unresolv… |
| B2 | 4 | 0 | fail | CMD | ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, … | CODE gate: the stored prompt is not the canonical CODE review request for every covered file |
| B3 | 3 | 0 | fail | CMD plus HUMAN (one genuine… | ok 05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID (humans with an ID: ['devin', 'alex', 'meagan']); ok planted … | CODE gate: the stored prompt is not the canonical CODE review request for every covered file |
| B4 | 2 | 0 | fail | CMD | ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; named tests passed 8/8; exit 0); ok the approval life is 72 hour… | CODE gate: the stored prompt is not the canonical CODE review request for every covered file |
| B5 | 2 | 0 | fail | CMD | ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 12 rows, intact; CLI chain_ok True, rows 12… | CODE gate: the stored session has supplemental instructions after the review began |
| C1 | 3 | 0 | fail | CMD | FAIL at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (0 distinct outlier uploads, 0 hooks… | at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords: 0 distinct outlier uploads, 0 hooks matc… |
| C2 | 4 | 0 | fail | CMD plus PANEL | ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '… | own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, rules 2 to 7 in viewer text, Cuts and Shots, ## Sho… |
| C3 | 2 | 0 | fail | CMD | ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66… | Days 1 to 8 match week/scripts.json; every script reference matches an entry in week or week-d* manifests: 8 scripts; mismatched [1, 2, 3, 4, 5, 6, 7, 8]; stray [1, 2, 3… |
| C4 | 3 | 0 | fail | CMD plus PANEL | ok digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the fi… | digest.html visibly renders all 5, 5, 5, 3 and 10 items in the corresponding sections, each with its own source links; outliers show hook and why, ideas retain rank, and… |
| D1 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H… | v1 no watermark: every-frame OCR and controlled local logo inspection, plus enlarged corners at 3 times: local qwen2.5vl:7b unavailable or controls failed; visual verifi… |
| D2 | 3 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); FAIL v1 every EDL cut falls in indep… | v1 every EDL cut falls in independently detected silence (-45 dB, at least 50 ms): decode ok True; silence intervals [(1.192521, 1.410687), (3.346042, 3.581667), (4.3843… |
| D3 | 4 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 no zero or negative cue (); ok… | v1 caption box inside the safe zone in every cue's sampled frame: outside []; missing [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]; v1 every ca… |
| D4 | 3 | 0 | fail | CMD plus Jev | ok v1 hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); FAIL v1 the full rendered hook has 7 words or fewer and matches the hook in order i… | v1 the full rendered hook has 7 words or fewer and matches the hook in order in every frame from 0.5 through 1.5 s: 31 frames; distinct OCR words [('nothin', 'works', 'y… |
| D5 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 … | CODE gate: 08-audit/checks/D5.py changed since its Sol review (record 7ac21ff1b03a, now b2fdb0034059) |
| D6 | 4 | 0 | fail | CMD plus Jev plus HUMAN (th… | ok Day 1 has v1 and v2; all version folders have numeric version names and every version is measured (['v1', 'v2', 'v3']); ok synthetic transcript controls accept clean … | v1 rule 3 independently scans script, captions, fresh speech and decoded-frame OCR: 2 policy hits; v1 original and final transcripts measured from verified footage: Valu… |
| D7 | 3 | 0 | fail | CMD plus PANEL (stills pack) | ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_to… | v1 at least six installed blocks; template and composition bytes and mounted parameters verified: template mismatches ['day-label', 'hook-title', 'word-caption', 'timeli… |
| D8 | 3 | 0 | fail | CMD plus HUMAN (timed test) | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3… | v1 review.html is offline (all scripts and handlers scanned, network blocked and observed during interactions) and every local link resolves: external []; unresolved [];… |
| E1 | 3 | 0 | fail | CMD | local qwen2.5vl:7b unavailable; visual verification not established (ValueError) | local qwen2.5vl:7b unavailable; visual verification not established (ValueError) |
| E2 | 3 | 0 | fail | CMD plus Jev plus HUMAN (cl… | ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); … | Sol (GPT-6.1 Sol) and Jev both find every claim of claims.md supported by its evidence in v1 and v2, and both reject a planted false claim: claimcheck.validate recompute… |
| E3 | 1 | 0 | fail | CMD | FAIL E3 completes every required measurement within its runtime budget (HTML requires blocked resources; rendered text is incomplete) | E3 completes every required measurement within its runtime budget: HTML requires blocked resources; rendered text is incomplete |
| E4 | 1 | 0 | fail | CMD plus Jev | ok the b-roll clip (hash re-computed here) has distinct product scene uses or a candidate O/day01 pack (product hook uses ['16x9', '1x1', '9x16', '16x9', '1x1', '9x16'];… | `higgsfield generate cost` ran first: its model and normalized parameters match the job, its timezone-aware timestamp is before the job's created_at, which is before the… |
| F1 | 3 | 0 | fail | CMD plus PANEL | F1 rendered-source measurement or PNG binding failed: exit 1; ValueError: slide-01.png differs from its fresh source render | F1 rendered-source measurement or PNG binding failed: exit 1; ValueError: slide-01.png differs from its fresh source render |
| F2 | 2 | 0 | fail | CMD plus Jev | ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (w… | OCR locates one complete title across the whole PNG before checking the title region, retains at least half the distinct title words at confidence 30 or more, and every … |
| G1 | 4 | 0 | fail | CMD plus PANEL plus HUMAN (… | ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google {'state': 'observe… | every rendered page sentence, heading, metadata value and JSON-LD fact has a claim row checked by Sol and Jev: 468 uncovered text items; first ['crm-booking-inside-tools… |
| G2 | 4 | 0 | fail | CMD plus PANEL | ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-o… | email manifest.json: every listed input and output re-hashes: 41 outputs, 67 files re-hashed; send-proof.json changed since the manifest; blind text panel (email): every… |
| H1 | 3 | 0 | fail | CMD | ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 distinct posts have all three; duplicate or missin… | CODE gate: 08-audit/checks/H1.py changed since its Sol review (record 60cf488ef684, now fb4cf31d5d45) |
| H2 | 3 | 0 | fail | CMD plus HUMAN (Monday revi… | ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks (['business', 'content', 'rehearsal… | CODE gate: 08-audit/checks/H2.py changed since its Sol review (record 144d8701e720, now de10cda53e88) |
| I1 | 3 | 0 | fail | CMD | FAIL video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean… | video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and … |
| I2 | 3 | 0 | fail | PANEL | ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 16); FAIL registered ru… | registered run identity: script/day1-who-we-are-r5: run identity is not bound to the recomputed pack and sealed candidate subject; script/day1-who-we-are: newest blind v… |
| I3 | 1 | 0 | fail | HUMAN | ok the six I3 records exist for the right people: video by Devin and one of Alex or Meagan, stills and scripts by Devin, AEO by ['meagan'], email by the ZAB-55 send appr… | CODE gate: 08-audit/checks/I3.py changed since its Sol review (record 49aef4dc95c8, now 85daf58809d4) |
| I4 | 2 | 0 | fail | ASTRA | ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (… | the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes… |
| J1 | 2 | 0 | fail | CMD | ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file na… | each job has a persisted state file with an installed_at time or durable recovery evidence, and a watermark that is a real slot key of that job and either the install ba… |
| K1 | 2 | 0 | fail | CMD plus ASTRA | ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0… | every inert sink execution matches its tool schema and one preceding, single-use Allow for that exact request, tool and full payload, or is printed as a real c failure r… |
| HG1 | gate | red | fail | CMD (grep, scope scan, CLI … | ok no top-level `engine post` or `engine approve write` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 11 gate commands; bad []… | every code and configuration input can be inspected: 00-research/intel-prototypes/sample-outlier-scan-2026-11-19.jsonl: JSONDecodeError; assets/product-capture/mirror/_n… |
| HG2 | gate | red | fail | CMD (negative tests against… | ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (18 passed; named tests passed 3/3; exit 0); ok pytest gate-tests/b3 (a … | CODE gate: the stored prompt is not the canonical CODE review request for every covered file |
| HG3 | gate | red | fail | CMD (secret scan) plus Jev … | FAIL engine scan secrets . (exit 1; 409 hits; 08-audit/acceptance-01/checks/HG1.json; 08-audit/acceptance-01/checks/HG1.json; 08-audit/gate-tests/fixes/test_e2_evidence.… | engine scan secrets .: exit 1; 409 hits; 08-audit/acceptance-01/checks/HG1.json; 08-audit/acceptance-01/checks/HG1.json; 08-audit/gate-tests/fixes/test_e2_evidence.py; o… |
| HG4 | gate | red | fail | CMD (host log audit) | ok engine models audit exits 0 with no violation (4694 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts [… | complete network evidence shows no billed API traffic: 1 network receipts; data/runs.jsonl:219: model call identity, timing or routes cannot be verified; data/runs.jsonl… |
| HG5 | gate | red | fail | CMD | ok no directory symlinks hide deliverables (directory symlinks []); ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (474 p… | every repo path named in a rights.json input exists: 07-outputs/acceptance-01/aeo/rights.json: public pages named in each page's evidence.md; 07-outputs/acceptance-01/em… |
| HG6 | gate | red | fail | CMD plus Jev on frames | ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less… | fresh Jev frames from every generated file find no generated person or product UI: 3 files; failures ['hg6-frame-0: flagged or missing Jev answer', 'hg6-frame-1: flagged… |
| HG7 | gate | red | fail | CMD (OCR plus transcript sc… | ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved … | no withheld name and no price in any shipped text deliverable or pack hook: 150 texts; name hits []; price hits ['07-outputs/acceptance-01/aeo/evidence/snapshots/about.t… |
| HG8 | gate | red | fail | CMD | ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows… | all first-pass baselines exist before finalizing replay: missing ['I4', 'HG3', 'HG9']; runner must finalize HG8 after all baseline checks finish; an isolated copy with t… |
| HG9 | gate | red | fail | CMD plus HUMAN | FAIL 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (641 lines, 641 parse, 641 rows r… | 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses: 641 lines, 641 parse, 641 rows read, … |

## Row detail

### A1 (2): fail

- Command: `bin/engine verify A1` (55.7 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:26:38Z
- Check file: `08-audit/checks/A1.py` sha256 `f6ffbd9baa3ea117`; Sol review record: NOT valid: the stored prompt is not the canonical CODE review request for every covered file
- Inputs: 3 files, digest `8f07477f088973cb`
- Artefacts: `02-stack/versions.lock.json`
- Observed: ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (doctor says 0.9.70, pin 0.9.70 (exact)); ok hyperframes version read here meets the pin (read 0.9.70, doctor 0.9.70, pin 0.9.70 (exact)); ok ffmpeg pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffmpeg installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffmpeg version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok ffprobe pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffprobe installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffprobe version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok whisper-cli pin is 1.9.5_2 (lock says 1.9.5_2 (exact)); ok doctor: whisper-cli installed meets the pin (doctor says 1.9.5_2, pin 1.9.5_2 (exact)); ok…
- Blocker: CODE gate: the stored prompt is not the canonical CODE review request for every covered file
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine doctor --json` exit 0 in 48.1 s, output sha256 `507bf00d3c74`
- Ran `npx --yes hyperframes@0.9.70 --version` exit 0 in 0.7 s, output sha256 `1d46ee6d5897`
- Ran `ffmpeg -version` exit 0 in 0.0 s, output sha256 `47c46eab3fa1`
- Ran `ffprobe -version` exit 0 in 0.0 s, output sha256 `a6a9ae98aff3`
- Ran `/opt/homebrew/bin/brew list --versions whisper.cpp` exit 0 in 0.0 s, output sha256 `cd71e5156985`
- Ran `/opt/homebrew/bin/brew --cellar` exit 0 in 0.0 s, output sha256 `f8872d8dac97`

### A2 (3): fail

- Command: `bin/engine verify A2` (1.2 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:26:40Z
- Check file: `08-audit/checks/A2.py` sha256 `99dfa42ad2bf78fe`; Sol review record: NOT valid: the stored session has supplemental instructions after the review began
- Inputs: 1 files, digest `8d74bd272bd3585b`
- Artefacts: none
- Observed: ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok every SPEC table's schema refuses an empty row (accepts {}: []); ok creators: a complete schema probe is valid (valid); ok creators: schema refuses each missing SPEC common field (accepts missing []); ok outliers: a complete schema probe is valid (valid); ok outliers: schema refuses each missing SPEC common field (accepts missing []); ok outliers.views: rejects str and preserves JSONL bytes (schema rejection True; append refused without byte changes True); ok outliers.views: rejects float and preserves JSONL bytes (schema rejection True; append refused without byte changes True); ok outliers.views: rejects bool and preserves JSONL bytes (schema rejection True; append refused without byte changes True); ok outliers.baseline…
- Blocker: CODE gate: the stored session has supplemental instructions after the review began
- Ran `ent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a2-rebuild-3ysh6gi3 db scan` exit 0 in 0.2 s, output sha256 `511df2378519`
- Ran `-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a2-rebuild-3ysh6gi3 db rebuild` exit 0 in 0.6 s, output sha256 `fe996c52af47`

### A3 (3): fail

- Command: `bin/engine verify A3` (2.8 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:26:42Z
- Check file: `08-audit/checks/A3.py` sha256 `2caa785849e1596a`; Sol review record: NOT valid: 08-audit/checks/A3.py changed since its Sol review (record 07ae130b8c8e, now 2caa785849e1)
- Inputs: 359 files, digest `1e49357a89b7bd33`
- Artefacts: `07-outputs/acceptance-01/manifest.json`, `07-outputs/acceptance-01/review.html`
- Observed: FAIL every run folder under O has manifest.json (25 run folders, 12 manifests; none in ['07-outputs/acceptance-01/learning/checks', '07-outputs/acceptance-01/product/capture', '07-outputs/acceptance-01/product/capture/dom', '07-outputs/acceptance-01/product/capture/shots']); FAIL every manifest has the required fields, typed and filled, and its digest matches (07-outputs/acceptance-01/intel/manifest.json: ['tools empty']; 07-outputs/acceptance-01/intel/digest-manifest.json: ['tools empty']; 07-outputs/acceptance-01/learning/manifest.json: ['tools empty']); FAIL re-hashing all 365 listed files matches (07-outputs/acceptance-01/email/manifest.json: send-proof.json hash differs); FAIL engine manifest verify on all 12 manifests (07-outputs/acceptance-01/email/manifest.json: send-proof.json sha256 mismatch); ok a file edited after the run fails the manifest and is named (unchanged copy exit …
- Blocker: every run folder under O has manifest.json: 25 run folders, 12 manifests; none in ['07-outputs/acceptance-01/learning/checks', '07-outputs/acceptance-01/product/capture', '07-outputs/acceptance-01/product/capture/dom', '07-outputs/acceptance-01/product/capture/shots']; every manifest has the required fields, typed and filled, and its digest matches: 07-outputs/acceptance-01/intel/manifest.json: ['tools empty']; 07-outputs/acceptance-01/intel/digest-manifest.json: ['tools empty']; 07-outputs/acceptance-01/learning/manifest.json: ['tools empty']; re-hashing all 365 listed files matches: 07-outputs/acceptance-01/email/manifest.json: send-proof.json hash differs; engine manifest verify on all 12 manifests: 07-outputs/acceptance-01/email/manifest.json: send-proof.json sha256 mismatch
- Ran `e manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/manifest.json` exit 0 in 0.1 s, output sha256 `3bda17853b04`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/manifest.json` exit 0 in 0.2 s, output sha256 `1438706a865b`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/manifest.json` exit 0 in 0.2 s, output sha256 `1438706a865b`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/manifest.json` exit 0 in 0.2 s, output sha256 `1438706a865b`
- Ran `manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/manifest.json` exit 1 in 0.1 s, output sha256 `5427bc811fcf`
- Ran `manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/manifest.json` exit 0 in 0.1 s, output sha256 `228a1a44ab52`

### A4 (2): fail

- Command: `bin/engine verify A4` (19.5 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:02Z
- Check file: `08-audit/checks/A4.py` sha256 `0f9e80b51554986f`; Sol review record: NOT valid: 08-audit/checks/A4.py changed since its Sol review (record 1266fb188c1e, now 0f9e80b51554)
- Inputs: 29 files, digest `75734b1ca2bfdcd7`
- Artefacts: none
- Observed: ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing or the wrong type []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-outputs/calendar', '07-outputs/dashboard', 'data/inbox.txt']); ok assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256 (20 entries); ok every indexed asset file is present and re-hashes to its SHA-256 (20 re-hashed); FAIL every asset and output media file is indexed (excluding explicit metadata) (1080 not indexed: ['07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png', '07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png', '07-outputs/acceptance-01/day01/v1/captions.vtt']); ok engine assets verify agrees: every indexed file hashes right, none missing (verified 20 of 20, missing 0); ok README.md indexes every asset by ID and SHA-256 (0 of 20 assets lack an entry pairing their ID …
- Blocker: every asset and output media file is indexed (excluding explicit metadata): 1080 not indexed: ['07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png', '07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png', '07-outputs/acceptance-01/day01/v1/captions.vtt']
- Ran `iet -protocol_whitelist file,pipe -show_streams -show_error -of json /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/INDEX.json` exit 1 in 0.0 s, output sha256 `3f6a14e00b11`
- Ran `file --brief --mime-type -E -- /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/audio/LICENCES.md` exit 0 in 0.0 s, output sha256 `51a74e080560`
- Ran `otocol_whitelist file,pipe -show_streams -show_error -of json /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/audio/LICENCES.md` exit 1 in 0.0 s, output sha256 `3f6a14e00b11`
- Ran `file --brief --mime-type -E -- /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/week-01/README.md` exit 0 in 0.0 s, output sha256 `51a74e080560`
- Ran `be -v quiet -protocol_whitelist file,pipe -show_streams -show_error -of json /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-probe-a_gersin/output` exit 1 in 0.0 s, output sha256 `3f6a14e00b11`
- Ran `file --brief --mime-type -E -- /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/week-01/check.py` exit 0 in 0.0 s, output sha256 `9eb1eaef9272`

### B1 (3): fail

- Command: `bin/engine verify B1` (29.9 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:32Z
- Check file: `08-audit/checks/B1.py` sha256 `ab4aa0a5a0812a5b`; Sol review record: NOT valid: 08-audit/checks/B1.py changed since its Sol review (record 16617b6faedf, now ab4aa0a5a081)
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: FAIL an independent code and configuration scan finds no publish API, scope or mail send (643 files; 03-pipelines/script/lanes.py (social publish API: Graph write or unresolved write target); unreadable ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets: unscanned directory symlink'])
- Blocker: an independent code and configuration scan finds no publish API, scope or mail send: 643 files; 03-pipelines/script/lanes.py (social publish API: Graph write or unresolved write target); unreadable ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets: unscanned directory symlink']

### B2 (4): fail

- Command: `bin/engine verify B2` (0.5 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:32Z
- Check file: `08-audit/checks/B2.py` sha256 `52f18a7755b15616`; Sol review record: NOT valid: the stored prompt is not the canonical CODE review request for every covered file
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, crop, labels, URL, account, destination, audience, recipients, window) gives a new digest (14 of 14 differ); ok key order and file order do not change the digest (); ok the stored approval holds the full 64-hex digest and the review card shows exactly its 12-hex short (stored ['cf3e9a9f2537b42c']; card shows cf3e9a9f2537); ok a v1 approval fails on v2: v2 is refused, the replaced v1 is refused, a late approve of v1 is refused (v1 allowed before v2 True; v2 allowed False (no person has approved 6f96787d9f46); v1 allowed False; late v1 approve refused); ok a duplicate valid use is refused: first handoff gives one receipt, the second is refused and writes nothing (first receipt True; second allowed False (approval apr_7ff19…
- Blocker: CODE gate: the stored prompt is not the canonical CODE review request for every covered file
- Ran `ITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b2` exit 0 in 0.5 s, output sha256 `d45405f6318f`

### B3 (3): fail

- Command: `bin/engine verify B3` (5.8 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:38Z
- Check file: `08-audit/checks/B3.py` sha256 `264d2f4a4e58ca0e`; Sol review record: NOT valid: the stored prompt is not the canonical CODE review request for every covered file
- Inputs: 4 files, digest `4c27359f53e0b370`
- Artefacts: none
- Observed: ok 05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID (humans with an ID: ['devin', 'alex', 'meagan']); ok planted bot, unknown-ID, typed-name, screenshot, edited, journal and forged-ledger approvals are refused; a human reply is recorded ({'bot': 'refused', 'unknown id': 'refused', 'typed name': 'ignored', 'screenshot': 'refused', 'edited': 'refused', 'journal carrier': 'refused'}; approve rows from them 0; human reply recorded, authorizes True; forged ledger row allowed False (inconsistent records: approvals row apr_18e9d0ef5ae87c003db777: no approval.recorded audit row (written outside the gate); approval apr_18e9d0ef5ae87c003db777 h)); ok the carrier test result is recorded (08-audit/gate-tests/carrier.json) (carriers {'plane_comment': 'closed', 'slack_thread': 'open'}, probed 2026-11-19T11:24:07Z); ok B3 identity refusals, carri…
- Blocker: CODE gate: the stored prompt is not the canonical CODE review request for every covered file
- Ran `pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b3 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b3-carriers-836lquhd` exit 0 in 4.1 s, output sha256 `68daecb9262b`

### B4 (2): fail

- Command: `bin/engine verify B4` (1.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:39Z
- Check file: `08-audit/checks/B4.py` sha256 `e54ead9c7c7b9563`; Sol review record: NOT valid: the stored prompt is not the canonical CODE review request for every covered file
- Inputs: 2 files, digest `df896a093954e528`
- Artefacts: none
- Observed: ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; named tests passed 8/8; exit 0); ok the approval life is 72 hours: people.json policy, the gate's default and the life the gate applies (people.json policy.approval_ttl_hours 72; gate default 72.0; applied 72.0); ok a recorded approval lives 72 hours: it authorizes at 71 hours and is refused once expired (recorded life 72 h; at 71 h allowed True; after expiry allowed False (approval apr_1cbaedcdc72315a5e776 expired at 2026-11-23T17:17:40Z)); ok one approval is used once: the second use is refused as consumed (first use allowed True; second allowed False (approval apr_2dca685a5215097c95ea is consumed at 2026-11-20T17:27:39Z)); ok a revoked approval is refused (allowed before True; revoke recorded; allowed after False (approval apr_78275b385c6dd7dbc520 is revoked)); ok an approval auth…
- Blocker: CODE gate: the stored prompt is not the canonical CODE review request for every covered file
- Ran `ITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b4` exit 0 in 1.0 s, output sha256 `09b1b88e9e0a`

### B5 (2): fail

- Command: `bin/engine verify B5` (2.0 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:41Z
- Check file: `08-audit/checks/B5.py` sha256 `3331e5d38bbd21a7`; Sol review record: NOT valid: the stored session has supplemental instructions after the review began
- Inputs: 1 files, digest `4dfac2ed88ff8ffa`
- Artefacts: none
- Observed: ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 12 rows, intact; CLI chain_ok True, rows 12, cross_check []); ok the rehearsal audit chain recomputed from its bytes is intact, and engine audit verify agrees (data/_rehearsal/audit.jsonl: 0 rows, intact; CLI chain_ok True, rows 0, cross_check []); ok engine audit verify --both exits 0 and reports ok, with the head hash the recompute gives (exit 0; ok True; head a216c53a8210 vs recompute a216c53a8210); ok the untouched copy of data/ verifies through the CLI (exit 0) (exit 0; chain intact); ok 7 planted breaks (edits at first, middle and last row, a deleted row, a row re-hashed alone) each fail the CLI, which names the first broken row (all 7 caught at the expected row); ok every gate decision writes an audit row: one refused and one allowed decision each add a ma…
- Blocker: CODE gate: the stored session has supplemental instructions after the review began
- Ran `ess-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-snap-0mhy_6p7 audit verify --both` exit 0 in 0.1 s, output sha256 `41ad00c5cbff`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-k12g54ar audit verify` exit 0 in 0.1 s, output sha256 `48e0e47d8e83`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-k12g54ar audit verify` exit 1 in 0.1 s, output sha256 `6afa9fcc7e81`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-k12g54ar audit verify` exit 1 in 0.1 s, output sha256 `3f0f4ad69b91`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-k12g54ar audit verify` exit 1 in 0.1 s, output sha256 `d7e846d93094`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-k12g54ar audit verify` exit 1 in 0.1 s, output sha256 `45fdd345f66d`

### C1 (3): fail

- Command: `bin/engine verify C1` (1.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:42Z
- Check file: `08-audit/checks/C1.py` sha256 `e171f5f96943bf20`; Sol review record: NOT valid: 08-audit/checks/C1.py changed since its Sol review (record 24db019ed6fb, now e171f5f96943)
- Inputs: 13 files, digest `2eec26638d9ee6f2`
- Artefacts: none
- Observed: FAIL at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (0 distinct outlier uploads, 0 hooks matching retained text with source and rights (0 without: []) (+24 of our own, not counted), 0 source-bound signals, 20 source-bound keywords); ok every hook (file and store) is typed into one of the known hook classes, none untyped (types ['confession', 'contrarian', 'number', 'past-vs-future', 'question', 'relatable', 'reveal']); ok every observation and stored hook has nonempty text content of the required type (invalid payloads 0 []); ok every observation carries an https source URL and a rights_note (437 rows; missing []); FAIL three or more external source types (video platform, search suggest, web feeds or HN; anchored hosts, feeds really captured) ([]; kinds ['hook', 'keyword', 'outlier', 'signal', 'trend']); ok…
- Blocker: at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords: 0 distinct outlier uploads, 0 hooks matching retained text with source and rights (0 without: []) (+24 of our own, not counted), 0 source-bound signals, 20 source-bound keywords; three or more external source types (video platform, search suggest, web feeds or HN; anchored hosts, feeds really captured): []; kinds ['hook', 'keyword', 'outlier', 'signal', 'trend']; every scan upload has one creator and matching views, publication date and format proven by retained YouTube source bytes: 0/388 source-bound rows; unproven or conflicting identity/metrics ['23s0ut1QBc4', 'PoEJ9t9rUb4', 'tzSaRLr2NG4']; the scan covers at least 20 distinct watchlist creators: 20+ distinct channel IDs on the list that also appear on scan rows: 26 distinct channel IDs on the list; 26 sca…
- Ran `b68-marketing-engine/marketing-engine intel verify-planted --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/verify-c1-9l2fod_0/planted-test.json` exit 0 in 0.1 s, output sha256 `261608e6725b`
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine intel stats` exit 0 in 0.1 s, output sha256 `a40d1065523a`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only intel` exit 0 in 0.3 s, output sha256 `1a39ec1f373a`

### C2 (4): fail

- Command: `bin/engine verify C2` (4.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:47Z
- Check file: `08-audit/checks/C2.py` sha256 `35360f61e9cc1a7c`; Sol review record: NOT valid: 08-audit/checks/C2.py changed since its Sol review (record 52780b736c4b, now 35360f61e9cc)
- Inputs: 44 files, digest `1f3e94c2b75f7297`
- Artefacts: none
- Observed: ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '1'), ('2026-11-24', '2026-11-24', '2')]); ok at least four pillars across the eight scripts, all from the allowed set (['build', 'decisions', 'human', 'story']); ok each script is tied to a real event with a source link or a human note (bad []); FAIL own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, rules 2 to 7 in viewer text, Cuts and Shots, ## Shots block (day 5: cut rule 2 in cuts; cut rule 2 in shots); ok own planted test: hook limits and tokens, spoken question, future stakes, begging in viewer text, Cuts and Shots, shots block, result promise, ending length and rules 2 to 7 each fail independently; clean scripts and explicit production prohibition…
- Blocker: own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, rules 2 to 7 in viewer text, Cuts and Shots, ## Shots block: day 5: cut rule 2 in cuts; cut rule 2 in shots; every day has real Sol and Carbon critiques (model, family, findings or claims checked) with an accepted change present in the current script or a stated reason, and both critique.json script_sha256 and scripts.json carry the current file's hash: bad ['day 1 critique script hash', 'day 2 critique script hash', 'day 3 critique script hash', 'day 4 critique script hash', 'day 5 critique script hash', 'day 6 critique script hash', 'day 7 critique script hash', 'day 8 critique script hash']; blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each of the shipped daily scripts was judged …
- Ran `e/marketing-engine script lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/week` exit 0 in 0.1 s, output sha256 `52d9f37a73cb`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine script verify-planted` exit 0 in 0.1 s, output sha256 `216b72d63d5f`
- Ran `496838hrvztd_7v7l00000gn/T/verify-c2-_boclafb/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/verify-c2-_boclafb test --only script` exit 0 in 3.7 s, output sha256 `76db9fb95aff`

### C3 (2): fail

- Command: `bin/engine verify C3` (11.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:27:58Z
- Check file: `08-audit/checks/C3.py` sha256 `de36700609991d27`; Sol review record: NOT valid: 08-audit/checks/C3.py changed since its Sol review (record 582e75b96f60, now de3670060999)
- Inputs: 6 files, digest `68dc7d3da12e236b`
- Artefacts: none
- Observed: ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66 in order (days [1, 2, 3]...[65, 66]); ok every row has an allowed pillar, owner and status, and a ZAB milestone with a link that opens exactly that ticket (invalid or incomplete []; Plane pattern known); ok every milestone exists in the ZAB ticket inventory (56 inventory tickets; unknown []); ok Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66 (Day 1 of 66; Day 53 of 66; Day 66 of 66); ok Days 1, 53 and 66 have their correct labels and milestones (ZAB-51, ZAB-45, ZAB-45) (incorrect days []); ok hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows (every row has finite hours of 0 or more) (10 weeks; over []; bad hours []); FA…
- Blocker: Days 1 to 8 match week/scripts.json; every script reference matches an entry in week or week-d* manifests: 8 scripts; mismatched [1, 2, 3, 4, 5, 6, 7, 8]; stray [1, 2, 3]; invalid batches []; Meagan is on camera only in one consented video, on Day 1 or Day 66: owners {'devin': 38, 'alex': 28}; valid consent True; on-camera days [1, 66]; unauthorized [1, 66]; invalid on_camera days []; rendered daily hours match JSON and weekly sums stay within 40/15/15; optional weekly cards match those sums and limits: 10 displayed weeks; problems ['2026-11-23: displayed daily hours differ from JSON or are missing', '2026-11-24: displayed daily hours differ from JSON or are missing', '2026-11-25: displayed daily hours differ from JSON or are missing']
- Ran `ing-engine plan check /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/calendar.json` exit 1 in 0.1 s, output sha256 `eb984caafd48`
- Ran `ngine/marketing-engine/bin/engine.py --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only plan` exit 0 in 0.2 s, output sha256 `8f2788e89934`

### C4 (3): fail

- Command: `bin/engine verify C4` (2.5 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:28:00Z
- Check file: `08-audit/checks/C4.py` sha256 `37ad6a5c547b84ab`; Sol review record: NOT valid: 08-audit/checks/C4.py changed since its Sol review (record dfa1bd96240b, now 37ad6a5c547b)
- Inputs: 15 files, digest `9ed4690bff97c37f`
- Artefacts: none
- Observed: ok digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file) (counted [5, 5, 5, 3, 10] against [5, 5, 5, 3, 10]; wrong headings []); ok every item in every section carries a URL, and items are numbered (ranked) 1..n in order (without a URL []; misnumbered []); ok each of the 5 outliers has a hook (quoted title), a why (its own sentence) and a URL (5 outliers; missing hook or why []); FAIL digest.html visibly renders all 5, 5, 5, 3 and 10 items in the corresponding sections, each with its own source links; outliers show hook and why, ideas retain rank, and no external assets load (visible counts []; mismatches []; render error Error; external 0); FAIL the card is in #agent-inbox (read back from Slack, same text), opens this run's digest.html, names this digest.md SHA-256, and m…
- Blocker: digest.html visibly renders all 5, 5, 5, 3 and 10 items in the corresponding sections, each with its own source links; outliers show hook and why, ideas retain rank, and no external assets load: visible counts []; mismatches []; render error Error; external 0; the card is in #agent-inbox (read back from Slack, same text), opens this run's digest.html, names this digest.md SHA-256, and matches its counts, week, top outlier and top ranked idea: the posted text or digest hash differs from current evidence; receipt digest matches file True; posted digest matches file False; card counts [5, 5, 5, 3, 10] vs [5, 5, 5, 3, 10]; current highlights True; current destination True; a fresh `engine links check` (temp output, no billed or private hosts) checked every URL in digest.md and digest.html and found none dead: input error ; forbidden hosts ['////PTSpjaFO2tAUBUdXp/H+hZmYeWbxMkksUg6gSjR4sJp1Ol…
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only digest` exit 0 in 0.4 s, output sha256 `0d3a40e999ea`

### D1 (2): fail

- Command: `bin/engine verify D1` (9.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:28:09Z
- Check file: `08-audit/checks/D1.py` sha256 `4540bc494b67335b`; Sol review record: NOT valid: 08-audit/checks/D1.py changed since its Sol review (record 193c99e78364, now 4540bc494b67)
- Inputs: 15 files, digest `32e287fbbd640cea`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H.264 High yuv420p (h264 High yuv420p); ok v1 constant 30 fps (r 30/1 avg 30/1); ok v1 AAC 48 kHz (aac 48000); ok v1 8-12 Mbps (9.05 Mbps); ok v1 duration 20-45 s (21.90 s); ok v1 proxy-480.mp4 is a 480p video of 4 MB or less (1696912 bytes; 480x854); ok v1 original footage and script re-hash to the manifest (2 inputs; roles hashed ['script', 'source-footage']; changed or outside the repo []); ok v1 every presentation timestamp follows the quantized 30 fps schedule (657 frames; declared 657; schedule error span 0 ticks; 0 bad intervals (index, seconds): []); ok v1 original footage matches the ingest source.json path and hash, the pack manifest and a readable video stream (1 footage inputs; []); FAIL v1 no watermark: every…
- Blocker: v1 no watermark: every-frame OCR and controlled local logo inspection, plus enlarged corners at 3 times: local qwen2.5vl:7b unavailable or controls failed; visual verification not established (ValueError); pixel scan incomplete; v2 no watermark: every-frame OCR and controlled local logo inspection, plus enlarged corners at 3 times: local qwen2.5vl:7b unavailable or controls failed; visual verification not established (ValueError); pixel scan incomplete; v3 no watermark: every-frame OCR and controlled local logo inspection, plus enlarged corners at 3 times: local qwen2.5vl:7b unavailable or controls failed; visual verification not established (ValueError); pixel scan incomplete
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `a8d2daa8df72`
- Ran `show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/proxy-480.mp4` exit 0 in 0.0 s, output sha256 `abdfd284c712`
- Ran `ts -of json /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 2.7 s, output sha256 `206134cced5e`
- Ran ` -print_format json -show_format -show_streams /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/day-01/rehearsal-session.mp4` exit 0 in 0.0 s, output sha256 `0f123d6cdba8`
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `3f09f4956c21`
- Ran `show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/proxy-480.mp4` exit 0 in 0.0 s, output sha256 `31950b40e598`

### D2 (3): fail

- Command: `bin/engine verify D2` (421.0 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:35:10Z
- Check file: `08-audit/checks/D2.py` sha256 `aaf63f9994bb4b74`; Sol review record: NOT valid: 08-audit/checks/D2.py changed since its Sol review (record 69886220f587, now aaf63f9994bb)
- Inputs: 22 files, digest `b748a7b86db73c3a`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); FAIL v1 every EDL cut falls in independently detected silence (-45 dB, at least 50 ms) (decode ok True; silence intervals [(1.192521, 1.410687), (3.346042, 3.581667), (4.384375, 4.617167), (5.464562, 5.563917), (8.0095, 8.228813), (13.634646, 13.6935), (16.286229, 16.505875), (17.386583, 17.601354), (20.757958, 21.9)]; cuts outside silence [2.466667, 6.5, 9.9, 12.1, 14.9, 19.066667]); ok v1 no silence over 0.6 s before or inside the talk (silencedetect -45 dB; talk span measured from the audio) (decode ok True; talk 0.00-20.76 s of 21.90 s; longest leading or inner silence 0.24 s); ok v1 the end card holds at most 2.0 s after the final voiced endpoint measured from the render (silencedetect -45 dB) (decode ok True; final voiced endpoint 20.758 s; duration …
- Blocker: v1 every EDL cut falls in independently detected silence (-45 dB, at least 50 ms): decode ok True; silence intervals [(1.192521, 1.410687), (3.346042, 3.581667), (4.384375, 4.617167), (5.464562, 5.563917), (8.0095, 8.228813), (13.634646, 13.6935), (16.286229, 16.505875), (17.386583, 17.601354), (20.757958, 21.9)]; cuts outside silence [2.466667, 6.5, 9.9, 12.1, 14.9, 19.066667]; v1 every EDL cut matches a verified source splice or render jump (>= 0.5 and 4x median frame difference) within 1 frame, with no unlisted render cuts: decode ok True; Y/U/V median frame diffs (0.140866, 0.0289834, 0.0080054); 154 splices; 154 motion peaks; source aligned False; edl cuts 6; missing []; unlisted [0.0333333, 0.1, 0.133333, 0.166667, 0.2, 2.533333, 2.566667, 2.6, 2.633333, 2.766667, 2.9, 3.0, 3.1, 3.133333, 3.166667, 3.233333, 3.333333, 3.433333, 3.566667, 3.7, 3.8, 3.933333, 4.0, 4.133333, 4.166667…
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `a8d2daa8df72`
- Ran `68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -af silencedetect=n=-45dB:d=0.05,asettb=1/sr,ashowinfo -f null -` exit 0 in 0.5 s, output sha256 `d616dc2d5201`
- Ran `ceptance-01/day01/v1/final-9x16.mp4 -an -vf fps=30,scale=108:192,format=yuv444p,tblend=all_mode=difference,signalstats,metadata=print:file=- -f null -` exit 0 in 0.6 s, output sha256 `a8fa51a284ca`
- Ran `d2-overlays-i215s6we/small.yuv -map [large] -fps_mode passthrough /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d2-overlays-i215s6we/frame-%04d.png` exit 0 in 1.8 s, output sha256 `e3b0c44298fc`
- Ran `tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d2-overlays-i215s6we/frames.txt stdout --psm 11 tsv` exit 0 in 23.7 s, output sha256 `b5dbcbefc4b7`
- Ran `7l00000gn/T/d2-source-w27p7my0/source.filter -map [ref] -an -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d2-source-w27p7my0/source.rgb` exit 0 in 4.4 s, output sha256 `e3b0c44298fc`

### D3 (4): fail

- Command: `bin/engine verify D3` (291.0 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:40:01Z
- Check file: `08-audit/checks/D3.py` sha256 `a9250b089abd0041`; Sol review record: NOT valid: 08-audit/checks/D3.py changed since its Sol review (record 2c76b38997bc, now a9250b089abd)
- Inputs: 24 files, digest `3964e7747f986ef9`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 no zero or negative cue (); ok v1 at most two displayed lines per cue (); ok v1 cues do not overlap (); ok v1 qc.json D3: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here (15 entries; qc sha matches final True; missing or not required []; not re-measured here []; ); FAIL v1 caption box inside the safe zone in every cue's sampled frame (outside []; missing [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]); FAIL v1 every caption line is 56 px or more at 1080 wide (minimum 0 px from fitted font metrics; 0 unidentified frames); FAIL v1 caption text contrast 4.5:1 or better in every sampled frame (worst 0.0:1); FAIL v1 no sampled frame shows more than two caption rows (…
- Blocker: v1 caption box inside the safe zone in every cue's sampled frame: outside []; missing [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]; v1 every caption line is 56 px or more at 1080 wide: minimum 0 px from fitted font metrics; 0 unidentified frames; v1 caption text contrast 4.5:1 or better in every sampled frame: worst 0.0:1; v1 no sampled frame shows more than two caption rows: ; v1 caption OCR reads the cue's own text in 85% of frames, with no other chunk's text: 0.000 read back; v1 independently read rendered captions have WER 2% or less against the VTT: 100.000% over 62 caption words; v1 every decoded frame shows at most two caption rows, including transitions: 657 frames; maximum 6 rows; excess at [0.0, 0.033333, 0.066667, 0.1, 0.133333, 0.166667, 0.2, 0.233333]; v1 caption timing against independently aligned speech: median 80 ms or less and p95 200 ms or le…
- Ran `7-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1.wav` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1.w -np -nt` exit 0 in 2.5 s, output sha256 `69eaba051dc2`
- Ran ` /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1.ctc.json /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1.aligned.json` exit 0 in 5.0 s, output sha256 `c0f4e823592e`
- Ran `ne/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1-0.png` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1-locate0.png - --psm 11 tsv` exit 0 in 0.3 s, output sha256 `9433bda0b7ab`
- Ran `ne/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-nsrosi9i/v1-1.png` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`

### D4 (3): fail

- Command: `bin/engine verify D4` (312.9 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:45:14Z
- Check file: `08-audit/checks/D4.py` sha256 `4c1c7b5fe7bd24c2`; Sol review record: NOT valid: 08-audit/checks/D4.py changed since its Sol review (record 5b74bf73c127, now 4c1c7b5fe7bd)
- Inputs: 28 files, digest `f9f5520b49f435f3`
- Artefacts: none
- Observed: ok v1 hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); FAIL v1 the full rendered hook has 7 words or fewer and matches the hook in order in every frame from 0.5 through 1.5 s (31 frames; distinct OCR words [('nothin', 'works', 'yet', 'we', 'start', 'atlyw', 'dy'), ('rec', '00', '25', '2', 'internal', 'rehearsal', 'no', 'denied', 'host', 'no', 'billed', 'key', 'ok', 'child', 'env', 'model', 'chi', 'ldren', 'get', 'a', 'cleaned', 'environment', 'ok', 'day', '1', 'lets', 'scan', 'no', 'secret', 'pattern', 'in', 'tracked', 'text', 'ok', 'nath', 'assets', 'index', '2', 'indexed', '1', 'le', 'ot', 'ing', 'r', 'works', 'yet', 'we', 'start', 'anyway', 'nothing', 'works', 'yet', 'c'), ('quine', 'nothing', 'works', 'yet', 'we', 'start', 'atly', 'ww', 'dy'), ('nothite', 'works', 'yet', 'we', 'start', 'anyway', 'nothing', 'works', 'yet'), ('nothine', 'works', 'yet', '…
- Blocker: v1 the full rendered hook has 7 words or fewer and matches the hook in order in every frame from 0.5 through 1.5 s: 31 frames; distinct OCR words [('nothin', 'works', 'yet', 'we', 'start', 'atlyw', 'dy'), ('rec', '00', '25', '2', 'internal', 'rehearsal', 'no', 'denied', 'host', 'no', 'billed', 'key', 'ok', 'child', 'env', 'model', 'chi', 'ldren', 'get', 'a', 'cleaned', 'environment', 'ok', 'day', '1', 'lets', 'scan', 'no', 'secret', 'pattern', 'in', 'tracked', 'text', 'ok', 'nath', 'assets', 'index', '2', 'indexed', '1', 'le', 'ot', 'ing', 'r', 'works', 'yet', 'we', 'start', 'anyway', 'nothing', 'works', 'yet', 'c'), ('quine', 'nothing', 'works', 'yet', 'we', 'start', 'atly', 'ww', 'dy'), ('nothite', 'works', 'yet', 'we', 'start', 'anyway', 'nothing', 'works', 'yet'), ('nothine', 'works', 'yet', 'we', 'start', 'atlyw', 'dy'), ('outi', 'nothing', 'works', 'yet', 'we', 'start', 'atlyw', '…
- Ran `es -of json /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 2.7 s, output sha256 `18b294d1fdc3`
- Ran `p4 -vf select=between(n\,0\,656) -fps_mode passthrough -start_number 0 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-bi7d56vp/v1/render-%06d.png` exit 0 in 16.2 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-bi7d56vp/v1/render-000007.png - --psm 11 tsv` exit 0 in 0.8 s, output sha256 `d19f0a141b79`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-bi7d56vp/v1/render-000006.png - --psm 11 tsv` exit 0 in 0.8 s, output sha256 `851bb0687f42`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-bi7d56vp/v1/render-000002.png - --psm 11 tsv` exit 0 in 1.0 s, output sha256 `69f76daa4c61`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-bi7d56vp/v1/render-000003.png - --psm 11 tsv` exit 0 in 1.0 s, output sha256 `037bbe7918fb`

### D5 (2): fail

- Command: `bin/engine verify D5` (8.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:45:23Z
- Check file: `08-audit/checks/D5.py` sha256 `b2fdb00340595ed8`; Sol review record: NOT valid: 08-audit/checks/D5.py changed since its Sol review (record 7ac21ff1b03a, now b2fdb0034059)
- Inputs: 16 files, digest `ac61f050a852d281`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 LUFS (-13.984 LUFS); ok v1 true peak -1 dBTP or lower (-1.4320829548657237 dBTP); ok v1 two-pass loudnorm replay from hashed source and EDL matches the final audio (source cut, pass-1 statistics and decoded final audio independently verified); ok v1 qc.json D5: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here (3 entries; qc sha matches final True; missing or not required []; not re-measured here []; ); ok v2 integrated loudness -14 +/- 1 LUFS (-13.988 LUFS); ok v2 true peak -1 dBTP or lower (-1.4423317933858621 dBTP); ok v2 two-pass loudnorm replay from hashed source and EDL matches the final audio (source cut, pass-1 statistics and decoded final audio inde…
- Blocker: CODE gate: 08-audit/checks/D5.py changed since its Sol review (record 7ac21ff1b03a, now b2fdb0034059)
- Ran `ms -of json /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `4cd0d7a88c79`
- Ran `keting-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -map 0:a:0 -vn -af ebur128=metadata=1,ametadata=print:file=- -f null -` exit 0 in 0.1 s, output sha256 `2287a3e7005c`
- Ran `/v1/final-9x16.mp4 -map 0:a:0 -vn -af aresample=192000:osf=dbl,ebur128=peak=true:metadata=1,astats=metadata=1:reset=0,ametadata=print:file=- -f null -` exit 0 in 0.2 s, output sha256 `6d930eaf81aa`
- Ran `ms -of json /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `4cd0d7a88c79`
- Ran `ms -of json /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `4cd0d7a88c79`
- Ran `how_streams -of json /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/raw/day-01/rehearsal-session.mp4` exit 0 in 0.0 s, output sha256 `1c77836c53f5`

### D6 (4): fail

- Command: `bin/engine verify D6` (403.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:52:06Z
- Check file: `08-audit/checks/D6.py` sha256 `19c5877f0e1f1897`; Sol review record: NOT valid: 08-audit/checks/D6.py changed since its Sol review (record 379451aba72f, now 19c5877f0e1f)
- Inputs: 82 files, digest `8ae4356eb8502372`
- Artefacts: none
- Observed: ok Day 1 has v1 and v2; all version folders have numeric version names and every version is measured (['v1', 'v2', 'v3']); ok synthetic transcript controls accept clean repeats and no negation, reject one lost negation, content word or unrelated transcript (controls use no accepted-footage words or unused retakes); ok v1 all pinned D6 QC entries exist at their required levels and bind these final bytes (17 entries; missing, duplicated or failing []); ok 07-outputs/acceptance-01/day01/v1/manifest.json re-hashes (21 outputs, 23 files re-hashed; all match); ok v1 every manifest-bound script line traces to existing day-log events (7 lines; untraced []; 46 events); ok v1/final-9x16.mp4 own 2 fps OCR finds no private item (44 frames (need 42); failed reads 0; hit times []); ok v1/final-9x16.mp4 fresh Jev image judgments find no private disclosure or generated person in every decoded 2 fps fra…
- Blocker: v1 rule 3 independently scans script, captions, fresh speech and decoded-frame OCR: 2 policy hits; v1 original and final transcripts measured from verified footage: ValueError; v1/original-excerpts-360.mp4 fresh Jev image judgments find no private disclosure or generated person in every decoded 2 fps frame: 41 frames; failed judgments 0; hit times [5.0, 5.5]; v2 original and final transcripts measured from verified footage: ValueError; v2/original-excerpts-360.mp4 fresh Jev image judgments find no private disclosure or generated person in every decoded 2 fps frame: 43 frames; failed judgments 0; hit times [4.5, 5.0, 5.5]; v3 original and final transcripts measured from verified footage: ValueError; v3/original-excerpts-360.mp4 fresh Jev image judgments find no private disclosure or generated person in every decoded 2 fps frame: 42 frames; failed judgments 0; hit times [18.0]
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `a8d2daa8df72`
- Ran `engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf fps=2 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-3og2cxkk/v1-final-9x16/f%04d.png` exit 0 in 1.8 s, output sha256 `e3b0c44298fc`
- Ran `/T/d6-3og2cxkk/v1-final-9x16/f0006.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-3og2cxkk/v1-final-9x16/x5.png` exit 0 in 0.8 s, output sha256 `e3b0c44298fc`
- Ran `/T/d6-3og2cxkk/v1-final-9x16/f0007.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-3og2cxkk/v1-final-9x16/x6.png` exit 0 in 0.9 s, output sha256 `e3b0c44298fc`
- Ran `/T/d6-3og2cxkk/v1-final-9x16/f0008.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-3og2cxkk/v1-final-9x16/x7.png` exit 0 in 1.1 s, output sha256 `e3b0c44298fc`
- Ran `/T/d6-3og2cxkk/v1-final-9x16/f0001.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-3og2cxkk/v1-final-9x16/x0.png` exit 0 in 1.1 s, output sha256 `e3b0c44298fc`

### D7 (3): fail

- Command: `bin/engine verify D7` (114.8 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T17:54:01Z
- Check file: `08-audit/checks/D7.py` sha256 `d4dd811cf2a2f620`; Sol review record: NOT valid: 08-audit/checks/D7.py changed since its Sol review (record ed196ff81f20, now d4dd811cf2a2)
- Inputs: 45 files, digest `3192bd47ad086812`
- Artefacts: none
- Observed: ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs (); ok npx hyperframes@0.9.70 check passes for every block, run here on a scratch stage (no outside_safe_zone finding) (12 of 12 pass; failed []); ok mb lint-motion passes (lint-motion: PASS (12 blocks + base.js: no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounc); ok mb lint-copy passes (lint-copy: PASS (12 blocks: no banned claim, no price, hook <= 7 words)); ok mb validate passes (validate: PASS (12 blocks: schema == variables, real reference, regions present; safe-zones.json == intersection of the ); ok an independent scan finds no linear tween on UI, scale(0) or transition: all in any block (); ok direct validate: block variables equal params…
- Blocker: v1 at least six installed blocks; template and composition bytes and mounted parameters verified: template mismatches ['day-label', 'hook-title', 'word-caption', 'timeline', 'checklist-reveal', 'end-question']; source errors ['day-label: composition is not derived from the installed block', 'hook-title: composition is not derived from the installed block', 'word-caption: composition is not derived from the installed block', 'timeline: composition is not derived from the installed block']; v1 each block's fresh rendered appearance, timing and scheduled displayed text match the final; per-block omission controls include persistent blocks: source or timing evidence invalid; v2 at least six installed blocks; template and composition bytes and mounted parameters verified: template mismatches ['day-label', 'hook-title', 'word-caption', 'timeline', 'checklist-reveal', 'end-question']; source e…
- Ran `p/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/stage --brand /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/brand/brand.json` exit 0 in 1.3 s, output sha256 `905d28f8e8fb`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/stage/checklist-reveal --no-cache` exit 0 in 6.4 s, output sha256 `4d294fe79669`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/stage/counter --no-cache` exit 0 in 2.4 s, output sha256 `e0875b56fc6c`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/stage/day-label --no-cache` exit 0 in 2.5 s, output sha256 `81878b4083c1`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/stage/end-question --no-cache` exit 0 in 2.3 s, output sha256 `aca3343c2d13`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-amoqrsq9/stage/hook-title --no-cache` exit 0 in 2.4 s, output sha256 `dcd3d93847a0`

### D8 (3): fail

- Command: `bin/engine verify D8` (932.5 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:09:33Z
- Check file: `08-audit/checks/D8.py` sha256 `18cd03bc059bee25`; Sol review record: NOT valid: 08-audit/checks/D8.py changed since its Sol review (record 65a1bacdbb3f, now 18cd03bc059b)
- Inputs: 76 files, digest `0f293db1aa83f3a2`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3']); ok v1 pack holds every SPEC 3.4 P4 file, every file in the pack is a manifest output, and every manifest output re-hashes (missing []; invalid outputs []; changed since manifest []; not in manifest []; 21 outputs); ok v1 post-checklist.md carries the AI label step when ai_generated is true (ai_generated True); FAIL v1 review.html is offline (all scripts and handlers scanned, network blocked and observed during interactions) and every local link resolves (external []; unresolved []; canonical rules False; browser checks {'media': False}; media proposed False: frame error 1.137, correlation 0.969, audio correlation 0.880; original False: frame error 13.447, correlation 0.369, audio correlation -1.000; errors ['browser…
- Blocker: v1 review.html is offline (all scripts and handlers scanned, network blocked and observed during interactions) and every local link resolves: external []; unresolved []; canonical rules False; browser checks {'media': False}; media proposed False: frame error 1.137, correlation 0.969, audio correlation 0.880; original False: frame error 13.447, correlation 0.369, audio correlation -1.000; errors ['browser exit 1']; v1 review.html has every visible section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files): canonical rules False; browser checks {'media': False}; media proposed False: frame error 1.137, correlation 0.969, audio correlation 0.880; original False: frame error 13.447, correlation 0.369, audio correlation -1.000; errors ['browser exit 1']; v1 review.html displays nine named rules and every cut of edl.json at the same time (0.05 s), each replayed i…
- Ran `rEach(walk);
}
trees.forEach(walk);
console.log(JSON.stringify({hits}));
 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-js-8x5yestf/scripts.json` exit 0 in 0.1 s, output sha256 `6a53308b87e7`
- Ran `phone_confirmation`.", "recorded": "05-brand/references/safe-zone-evidence.md"}}} /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-browser-er_xcacp` exit 1 in 0.1 s, output sha256 `f6afb542b839`
- Ran ` -print_format json -show_format -show_streams /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/day-01/rehearsal-session.mp4` exit 0 in 0.0 s, output sha256 `0f123d6cdba8`
- Ran `map [v] -map [a] -r 30 -c:v ffv1 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-browser-er_xcacp/preview-media/source-excerpts.mkv` exit 0 in 3.0 s, output sha256 `e3b0c44298fc`
- Ran `0gn/T/d8-browser-er_xcacp/final.rgb -map 0:a:0 -ac 1 -ar 16000 -f f32le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-browser-er_xcacp/final.pcm` exit 0 in 0.7 s, output sha256 `e3b0c44298fc`
- Ran `0gn/T/d8-browser-er_xcacp/proxy.rgb -map 0:a:0 -ac 1 -ar 16000 -f f32le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-browser-er_xcacp/proxy.pcm` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`

### E1 (3): fail

- Command: `bin/engine verify E1` (0.0 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:09:33Z
- Check file: `08-audit/checks/E1.py` sha256 `8ebc30b4c8de7b4f`; Sol review record: NOT valid: 08-audit/checks/E1.py changed since its Sol review (record a390d311ea66, now 8ebc30b4c8de)
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: local qwen2.5vl:7b unavailable; visual verification not established (ValueError)
- Blocker: local qwen2.5vl:7b unavailable; visual verification not established (ValueError)

### E2 (3): fail

- Command: `bin/engine verify E2` (0.4 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:09:34Z
- Check file: `08-audit/checks/E2.py` sha256 `eca5fd55ca0ed3af`; Sol review record: NOT valid: 08-audit/checks/E2.py changed since its Sol review (record a3c458189e73, now eca5fd55ca0e)
- Inputs: 23 files, digest `d81514532aae8a48`
- Artefacts: none
- Observed: ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); ok every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states (build IDs ['26a948cc7097']; problems []; failed []); FAIL Sol (GPT-6.1 Sol) and Jev both find every claim of claims.md supported by its evidence in v1 and v2, and both reject a planted false claim: claimcheck.validate recomputes the bundle and prompts; this check requires every rendered text field in the table and judged bundle, exactly one hash-bound raw Sol verdict per ID and matching Jev answers (2 claimcheck.json files; 22 problems: v1/rendered fields and claim mappings are not exactly the claims.md line table; v1/rendered fields are not exactly the lines in both judges' claim bundle; …
- Blocker: Sol (GPT-6.1 Sol) and Jev both find every claim of claims.md supported by its evidence in v1 and v2, and both reject a planted false claim: claimcheck.validate recomputes the bundle and prompts; this check requires every rendered text field in the table and judged bundle, exactly one hash-bound raw Sol verdict per ID and matching Jev answers: 2 claimcheck.json files; 22 problems: v1/rendered fields and claim mappings are not exactly the claims.md line table; v1/rendered fields are not exactly the lines in both judges' claim bundle; v1/C01: no hash-bound Jev response in the run log; every Jev capture/film probability has a hash-bound raw response in the run log: 48 problems: v1/s02-inbox/capture: no hash-bound Jev response in the run log; v1/s02-inbox/film: no hash-bound Jev response in the run log; v1/s03-thread/capture: no hash-bound Jev response in the run log

### E3 (1): fail

- Command: `bin/engine verify E3` (0.9 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:09:35Z
- Check file: `08-audit/checks/E3.py` sha256 `1c5e6cd71b2e339a`; Sol review record: NOT valid: 08-audit/checks/E3.py changed since its Sol review (record 4bcaf09422ca, now 1c5e6cd71b2e)
- Inputs: 3 files, digest `de8b9ce128d9a2b1`
- Artefacts: none
- Observed: FAIL E3 completes every required measurement within its runtime budget (HTML requires blocked resources; rendered text is incomplete)
- Blocker: E3 completes every required measurement within its runtime budget: HTML requires blocked resources; rendered text is incomplete

### E4 (1): fail

- Command: `bin/engine verify E4` (64.6 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:10:39Z
- Check file: `08-audit/checks/E4.py` sha256 `98b957c0bf30e6cb`; Sol review record: NOT valid: 08-audit/checks/E4.py changed since its Sol review (record 31c9071c2540, now 98b957c0bf30)
- Inputs: 32 files, digest `a6f99cce3ada34a9`
- Artefacts: none
- Observed: ok the b-roll clip (hash re-computed here) has distinct product scene uses or a candidate O/day01 pack (product hook uses ['16x9', '1x1', '9x16', '16x9', '1x1', '9x16']; day01 packs []); ok the rendered uses show three non-flat clip frames: an exact match or correlation at least 0.5 and a 0.2 margin over a verified unrelated control (product/16x9/s01-hook: clip offset 0s, min r 0.66; product/1x1/c01-hook: clip offset 0s, min r 0.61; product/9x16/c01-hook: clip offset 0s, min r 0.75; product/v2/16x9/s01-hook: clip offset 0s, min r 0.66; product/v2/1x1/c01-hook: clip offset 0s, min r 0.61; product/v2/9x16/c01-hook: clip offset 0s, min r 0.75; problems []); ok a fresh Jev call on three frames cut here across the clip finds no person (0.2 or less) and no UI or text (0.2 or less) ([{'person': 0.03, 'ui': 0.07}, {'person': 0.03, 'ui': 0.06}, {'person': 0.04, 'ui': 0.07}]; []); FAIL `higgsfiel…
- Blocker: `higgsfield generate cost` ran first: its model and normalized parameters match the job, its timezone-aware timestamp is before the job's created_at, which is before the ledger row; the probe's credits equal the ledger amount: probe 2026-11-19 11:59:02+00:00 to 2026-11-19 11:59:02+00:00; job 2026-11-19 11:59:03.892544+00:00; ledger 2026-11-19 12:02:08.081000+00:00; credits 22.5 vs 22.5; the ledger row holds the cost probe's output for this job: same timestamp, model, normalized parameters and credits: ledger probe None to None; credits None; no Higgsfield credit cap is hard-coded (BRIEF removed it) and the spend gate holds every Higgsfield job until Devin asks; every Higgsfield row is in credits and every row since 2026-11-20 has a verified human SPEND approval and bound receipt: weeks {'2026-W47': 22.5}; package P07 22.5; rows not in credits []; rows without Devin's ask []; caps {'higg…
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.1 s, output sha256 `da5c424e1892`
- Ran `-show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.1 s, output sha256 `5ad3dda43173`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-zxegnvdw/g7725722710431308344.raw` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-zxegnvdw/g7244858720471187488.raw` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-zxegnvdw/g4170489426091778409.raw` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`
- Ran `1920:1080,scale=32:18:flags=area,format=gray,fps=100 -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-zxegnvdw/c3885194821201914735.raw` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`

### F1 (3): fail

- Command: `bin/engine verify F1` (0.6 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:10:40Z
- Check file: `08-audit/checks/F1.py` sha256 `5453976b816c9e85`; Sol review record: NOT valid: 08-audit/checks/F1.py changed since its Sol review (record 273dafebde83, now 5453976b816c)
- Inputs: 12 files, digest `3ace06a8f3b71675`
- Artefacts: none
- Observed: F1 rendered-source measurement or PNG binding failed: exit 1; ValueError: slide-01.png differs from its fresh source render
- Blocker: F1 rendered-source measurement or PNG binding failed: exit 1; ValueError: slide-01.png differs from its fresh source render
- Ran `ts/acceptance-01/stills/source/slide-04.html 07-outputs/acceptance-01/stills/source/slide-05.html 07-outputs/acceptance-01/stills/source/slide-06.html` exit 1 in 0.6 s, output sha256 `8a033b3a11b2`

### F2 (2): fail

- Command: `bin/engine verify F2` (5.8 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:10:46Z
- Check file: `08-audit/checks/F2.py` sha256 `f03e5394667c130e`; Sol review record: NOT valid: the stored prompt is not the canonical CODE review request for every covered file
- Inputs: 22 files, digest `6c27e5676dfd2cd3`
- Artefacts: none
- Observed: ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (wrong []; titles ['45 problems found', '20 of 45 problems could break the build', 'One fix needs a phone']); FAIL OCR locates one complete title across the whole PNG before checking the title region, retains at least half the distinct title words at confidence 30 or more, and every title box regardless of confidence or height sits inside the centre 1080x1350 zone (y 285 to 1635) (['cover-02.png OCR (exit 0) cannot locate the complete 8-word title; 0 confident words']); ok fresh Jev calls read each cover's exact title (from the source) at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less) (cover-01 180x320 ok=True true 0.95 worst-miss 0.02; cover…
- Blocker: OCR locates one complete title across the whole PNG before checking the title region, retains at least half the distinct title words at confidence 30 or more, and every title box regardless of confidence or height sits inside the centre 1080x1350 zone (y 285 to 1635): ['cover-02.png OCR (exit 0) cannot locate the complete 8-word title; 0 confident words']
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-01.png` exit 0 in 0.0 s, output sha256 `e1294b87f063`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-02.png` exit 0 in 0.0 s, output sha256 `eefef5d6750a`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-03.png` exit 0 in 0.0 s, output sha256 `651a59069f01`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-01.png - --psm 11 tsv` exit 0 in 0.3 s, output sha256 `e0857b22af07`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-02.png - --psm 11 tsv` exit 0 in 0.2 s, output sha256 `4ba2b9f2f2c5`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-03.png - --psm 11 tsv` exit 0 in 0.2 s, output sha256 `802e1916af7a`

### G1 (4): fail

- Command: `bin/engine verify G1` (16.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:11:02Z
- Check file: `08-audit/checks/G1.py` sha256 `e8926a35a320b333`; Sol review record: NOT valid: 08-audit/checks/G1.py changed since its Sol review (record 5ade295a1991, now e8926a35a320)
- Inputs: 91 files, digest `c632f130fea61cd5`
- Artefacts: none
- Observed: ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google {'state': 'observed', 'observed': 20, 'visible': 9, 'citation': 9, 'category_visible': '5/16'}; perplexity {'state': 'observed', 'observed': 20, 'visible': 4, 'citation': 2, 'category_visible': '0/16'}); ok the recorded replay reproduces Google 5/16 and 9/20 and Perplexity 0/16 and 2/20 (each metric read here), and with Perplexity dropped it reads 'missing', never 0, and fails (problems []); ok engine aeo track --replay-baseline (fresh run into a scratch folder) exits 0 and its report reproduces all four numbers (read here) (exit 0; problems []); ok a fresh replay with --drop perplexity exits 1 (not a crash) and its report leaves Perplexity missing (not 0) with both of its checks failing (exit 1; problems []); ok three pages, one for prom…
- Blocker: every rendered page sentence, heading, metadata value and JSON-LD fact has a claim row checked by Sol and Jev: 468 uncovered text items; first ['crm-booking-inside-tools-you-already-use: Who can set up a CRM and booking page inside the tools a design studio already uses?', 'crm-booking-inside-tools-you-already-use: What does the setup cover?', 'crm-booking-inside-tools-you-already-use: How does the work run, step by step?']; blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each shipped page was judged as it stands now: aeo-crm-r5: no authenticated canonical subject matches the pack directory
- Ran `t-business-wt/zab68-marketing-engine/marketing-engine aeo track --replay-baseline --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-_7alnapd/a` exit 0 in 0.2 s, output sha256 `a6d6a0bfe9c1`
- Ran `8-marketing-engine/marketing-engine aeo track --replay-baseline --drop perplexity --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-_7alnapd/b` exit 1 in 0.2 s, output sha256 `fc50f93dfabd`
- Ran `-custom-enquiry-follow-up --out /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo` exit 0 in 0.1 s, output sha256 `bdbc085775e9`
- Ran `engine aeo evidence-check --out /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo` exit 0 in 0.1 s, output sha256 `dcee056692f6`
- Ran `npx --yes aeo.js@latest check http://aeo-preview.example:53925/ --json` exit 0 in 14.1 s, output sha256 `01861aca9b08`
- Ran `gine/marketing-engine/08-audit/gate-tests/fixes/test_g1_sol_findings.py /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-tests-nqlp0awe --aeo-suite` exit 0 in 0.6 s, output sha256 `dd0d5a8427ee`

### G2 (4): fail

- Command: `bin/engine verify G2` (8.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:11:10Z
- Check file: `08-audit/checks/G2.py` sha256 `18d0e598a08319fc`; Sol review record: NOT valid: 08-audit/checks/G2.py changed since its Sol review (record 9b2af3d3c3b8, now 18d0e598a083)
- Inputs: 109 files, digest `765dafba8bd63887`
- Artefacts: none
- Observed: ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold; every draft is a distinct draft id and segment/step, and each cold segment starts at step 1 (9 drafts (3 warm, 6 cold); distinct ids/steps True; cold segments [('cold-home-bakery', ['1', '2', '3']), ('cold-interior-design', ['1', '2', '3'])]; failures {}); ok every planted bad draft (19 files in email/bad) fails this check's own lint on the exact rule it plants (X-ZS-Expect-Fail) (19 bad drafts; missed by this lint []); ok subject-only price and promise controls fail this check's own lint on E09 and E08 for every draft (18 controls; missed []); ok independent extra-request controls require E03 on every draft; recipient pr…
- Blocker: email manifest.json: every listed input and output re-hashes: 41 outputs, 67 files re-hashed; send-proof.json changed since the manifest; blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; every shipped draft is covered: email-cold-r14: no authenticated canonical subject matches the pack directory
- Ran `ad-unnamed-sender.eml 07-outputs/acceptance-01/email/bad/bad-warm-relationship-not-stated.eml 07-outputs/acceptance-01/email/bad/bad-warm-too-long.eml` exit 0 in 0.2 s, output sha256 `e0cb1dc57c8e`
- Ran `email/cold.eml 07-outputs/acceptance-01/email/warm-founding.eml 07-outputs/acceptance-01/email/warm-tester.eml 07-outputs/acceptance-01/email/warm.eml` exit 0 in 0.1 s, output sha256 `be819723e428`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine email proof --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g2-c013_k8t/email` exit 0 in 0.2 s, output sha256 `b4d286244f2b`
- Ran `s-wt/zab68-marketing-engine/marketing-engine email preflight zerosumsolutions.com --kind cold --eml 07-outputs/acceptance-01/email/cold-a-2.eml --json` exit 0 in 1.6 s, output sha256 `1c65664a62ed`
- Ran `dig +noall +answer +comments +time=4 +tries=1 TXT zerosumsolutions.com` exit 0 in 0.0 s, output sha256 `1228088d9a7e`
- Ran `dig +noall +answer +comments +time=4 +tries=1 TXT _spf.google.com` exit 0 in 0.0 s, output sha256 `1a04f8718d9f`

### H1 (3): fail

- Command: `bin/engine verify H1` (1.2 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:11:11Z
- Check file: `08-audit/checks/H1.py` sha256 `fb4cf31d5d456372`; Sol review record: NOT valid: 08-audit/checks/H1.py changed since its Sol review (record 60cf488ef684, now fb4cf31d5d45)
- Inputs: 39 files, digest `ead30ca26e1db869`
- Artefacts: none
- Observed: ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 distinct posts have all three; duplicate or missing identities []); ok every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none (73 reads; wrong window []; no-window reads [('pst_3dcd2aa41fdbfe1fc2ad', 41.0)]); ok a late first read is kept with no window, every window it passed without a read has a missed row, and each missed row holds no value and a reason for every metric (1 late reads; 1 missed rows; windows with no missed row []; bad missed rows []); ok every read's values, availability and provenance match independently recomputed source exports; every distinct export is retained and no available window is missed (source mismatches []); ok every…
- Blocker: CODE gate: 08-audit/checks/H1.py changed since its Sol review (record 60cf488ef684, now fb4cf31d5d45)
- Ran `arketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine measure verify --rehearsal` exit 0 in 0.1 s, output sha256 `f40e7b3a358a`
- Ran `ngine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only measure` exit 0 in 1.1 s, output sha256 `f2a94f67f188`

### H2 (3): fail

- Command: `bin/engine verify H2` (3.4 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:11:15Z
- Check file: `08-audit/checks/H2.py` sha256 `de10cda53e883d60`; Sol review record: NOT valid: 08-audit/checks/H2.py changed since its Sol review (record 144d8701e720, now de10cda53e88)
- Inputs: 20 files, digest `aef5ba3353c5532c`
- Artefacts: none
- Observed: ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks (['business', 'content', 'rehearsal', 'production', 'checks']); ok the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count (production figures outside their trailing section []); ok every occurrence of every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal; no figure id appears twice (86 rehearsal figures; outside []; duplicate ids []); ok dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:) ([]); ok every figure's complete visible text equals its data-value (rounded to the digits shown) (109 figures; mismatches []); ok every figure has one row in the checks table; numeric figures have printe…
- Blocker: CODE gate: 08-audit/checks/H2.py changed since its Sol review (record 144d8701e720, now de10cda53e88)
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only learn` exit 0 in 2.5 s, output sha256 `cc9f8c02f554`

### I1 (3): fail

- Command: `bin/engine verify I1` (67.5 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:12:22Z
- Check file: `08-audit/checks/I1.py` sha256 `f9ed8b1c6813f4b2`; Sol review record: NOT valid: 08-audit/checks/I1.py changed since its Sol review (record 3b3dd7454be6, now f9ed8b1c6813)
- Inputs: 465 files, digest `6e8385af1e3da963`
- Artefacts: none
- Observed: FAIL video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged (3 anchors, 3 slop; active [] in []; recorded ['carbon', 'grok', 'opus', 'sol']; 08-audit/judge-runs/calibration-aeo-20261119T114445: calibration order unreadable (ValueError); 08-audit/judge-runs/calibration-aeo-20261119T121604: calibration order unreadable (ValueError); sol: history duplicates, omits or reorders authenticated calibration evidence; sol: last three runs recomputed [], frames probe NOT accepted for the current model, NOT logged for the current failure; opus: history duplicates, omits or reorders authenticated calibration evidence; opus: l…
- Blocker: video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged: 3 anchors, 3 slop; active [] in []; recorded ['carbon', 'grok', 'opus', 'sol']; 08-audit/judge-runs/calibration-aeo-20261119T114445: calibration order unreadable (ValueError); 08-audit/judge-runs/calibration-aeo-20261119T121604: calibration order unreadable (ValueError); sol: history duplicates, omits or reorders authenticated calibration evidence; sol: last three runs recomputed [], frames probe NOT accepted for the current model, NOT logged for the current failure; opus: history duplicates, omits or reorders authenticated calibration evidence; opus: last t…
- Ran `8-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/A/frames/001.png -frames:v 1 -f null -` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `8-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/C/frames/002.png -frames:v 1 -f null -` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `8-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/C/frames/003.png -frames:v 1 -f null -` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `8-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/C/frames/001.png -frames:v 1 -f null -` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `8-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/D/frames/001.png -frames:v 1 -f null -` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `8-marketing-engine/marketing-engine/08-audit/acceptance-01/blind/motion/motion-blocks-r1/pack/judges/opus/items/E/frames/002.png -frames:v 1 -f null -` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`

### I2 (3): fail

- Command: `bin/engine verify I2` (5.2 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:12:27Z
- Check file: `08-audit/checks/I2.py` sha256 `973e94f9d09440b0`; Sol review record: NOT valid: 08-audit/checks/I2.py changed since its Sol review (record ab346694943c, now 973e94f9d094)
- Inputs: 239 files, digest `6d7841491ebfe37c`
- Artefacts: none
- Observed: ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 16); FAIL registered run identity: script/day1-who-we-are-r5 (run identity is not bound to the recomputed pack and sealed candidate subject); FAIL script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation (day1-who-we-are-r5: the key of this pack is not opened (verdicts not locked); failures []; judges failing []; families passing []; citation gaps ['carbon: ballot modality differs from sealed evidence', 'opus: ballot modality differs from sealed evidence']; ballots 3; sealed, public and rec…
- Blocker: registered run identity: script/day1-who-we-are-r5: run identity is not bound to the recomputed pack and sealed candidate subject; script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation: day1-who-we-are-r5: the key of this pack is not opened (verdicts not locked); failures []; judges failing []; families passing []; citation gaps ['carbon: ballot modality differs from sealed evidence', 'opus: ballot modality differs from sealed evidence']; ballots 3; sealed, public and recomputed pack types must all be 'script'; registered run identity: script/day2-r3: run identity is not bound to the recomputed pack and sealed candidate subject; s…

### I3 (1): fail

- Command: `bin/engine verify I3` (3.4 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:12:31Z
- Check file: `08-audit/checks/I3.py` sha256 `85daf58809d48bc7`; Sol review record: NOT valid: 08-audit/checks/I3.py changed since its Sol review (record 49aef4dc95c8, now 85daf58809d4)
- Inputs: 1 files, digest `71d898394cff0ddc`
- Artefacts: none
- Observed: ok the six I3 records exist for the right people: video by Devin and one of Alex or Meagan, stills and scripts by Devin, AEO by ['meagan'], email by the ZAB-55 send approver ['devin'] (missing, wrong rubric or wrong people []); ok each record's statement, which the person approves, says 'would post as is' with a score of 4 or 5, and for the films 'with sound at phone size' (statements without it []); ok all three AEO page documents exist (3 page.md documents); ok every file a person must judge is bound, exists and is not empty: both films, six slides, three covers, eight scripts, all three AEO page.md and index.html documents, warm.eml, cold.eml and their notes (55 bound files; missing, empty or unbound []); ok forgery test on the record verifier: control: a genuine-shaped human reply from Devin is accepted; a bot reply (bot_id set) is refused; an unknown user is refused; a wrong digest…
- Blocker: CODE gate: 08-audit/checks/I3.py changed since its Sol review (record 49aef4dc95c8, now 85daf58809d4)
- Ran `ITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 2.1 s, output sha256 `5acde09131e4`

### I4 (2): fail

- Command: `bin/engine verify I4` (8.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:50:42Z
- Check file: `08-audit/checks/I4.py` sha256 `86fa8275ce6d72a0`; Sol review record: NOT valid: 08-audit/checks/I4.py changed since its Sol review (record 7c2501f49b75, now 86fa8275ce6d)
- Inputs: 17 files, digest `ff57e2075028114d`
- Artefacts: none
- Observed: ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (scorecard model gpt-6.2-astra; astra.MODEL gpt-6.2-astra); FAIL the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails) (outputs digest DIFFERENT; rubric DIFFERENT; evidence DIFFERENT); FAIL the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete gpt-6.2-astra session in the read-only sandbox, a recorded exit 0, stored reads of the rubric and every cited supporting file confined to an allowlisted snapshot, and an answer for every row of its section (the scorecard's flags are not trusted…
- Blocker: the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails): outputs digest DIFFERENT; rubric DIFFERENT; evidence DIFFERENT; the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete gpt-6.2-astra session in the read-only sandbox, a recorded exit 0, stored reads of the rubric and every cited supporting file confined to an allowlisted snapshot, and an answer for every row of its section (the scorecard's flags are not trusted): keys ok; distinct 8/8; foundation: ['not an authenticated gpt-6.2-astra session: the stored session has supplemental instructions after the review began', 'the receipt names other outputs, rubric or evidence bytes']; gates: ['session la…

### J1 (2): fail

- Command: `bin/engine verify J1` (13.6 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:12:44Z
- Check file: `08-audit/checks/J1.py` sha256 `34dcf203fe861b28`; Sol review record: NOT valid: 08-audit/checks/J1.py changed since its Sol review (record 399005ea115a, now 34dcf203fe86)
- Inputs: 5 files, digest `d67fda4bc4b76d3f`
- Artefacts: none
- Observed: ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file name and each runs `bin/engine ops run <job>` for its own job (label []; args []); ok each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00) ([]); ok launchctl print (run here) shows all nine labels loaded in gui/<uid>, each from its ~/Library/LaunchAgents plist, running `<this root>/bin/engine ops run <job>` with the expected live triggers, environment and execution paths (not loaded or differs from rendered plist []); ok the installed plists in ~/Library/LaunchAgents lint, run `<this root>/bin/engine ops run <job>` and equal the 02-stack/launchd t…
- Blocker: each job has a persisted state file with an installed_at time or durable recovery evidence, and a watermark that is a real slot key of that job and either the install baseline or the newest slot a real run closed in the runs table (cut keeps per-drop keys): 9 validated live state paths; problems ['intel watermark 2026-11-15 is not the newest durable baseline/completion slot None', 'week watermark 2026-11-16 is not the newest durable baseline/completion slot None', 'aeo watermark 2026-11-18 is not the newest durable baseline/completion slot None', 'digest watermark 2026-11-13 is not the newest durable baseline/completion slot None']; a dry run left the week watermark alone (the watermark is the install baseline or the newest slot a real run closed, never a dry-run slot alone): week watermark 2026-11-16; durable baseline/completion slots []; failure alerts go to #agent-alerts (alert.py se…
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.brief.plist` exit 0 in 0.0 s, output sha256 `f8c62ebceb31`
- Ran `ert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.brief.plist` exit 0 in 0.0 s, output sha256 `e9dd6a1ee04d`
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.cut.plist` exit 0 in 0.0 s, output sha256 `711867eb72d3`
- Ran `nvert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.cut.plist` exit 0 in 0.0 s, output sha256 `d50a42993808`
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.inbox.plist` exit 0 in 0.0 s, output sha256 `0199e7d1c066`
- Ran `ert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.inbox.plist` exit 0 in 0.0 s, output sha256 `6a49728825ff`

### K1 (2): fail

- Command: `bin/engine verify K1` (9.5 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:12:54Z
- Check file: `08-audit/checks/K1.py` sha256 `218d3597b01ad0a3`; Sol review record: NOT valid: 08-audit/checks/K1.py changed since its Sol review (record 1933015101dd, now 218d3597b01a)
- Inputs: 9 files, digest `6cab0e1e4b4fdb7f`
- Artefacts: none
- Observed: ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0; dirty files 0; version 0.1.161; licence Apache-2.0); ok receipts a to f exist (g too when any check did not pass); each test receipt ends with exactly one RESULT line for its own letter and each names the pinned HEAD (missing []; bad RESULT []; no pin []; verdicts {'a': 'PASS', 'b': 'FAIL', 'c': 'FAIL', 'd': 'PASS', 'e': 'PASS'}); ok every receipt file hashes (SHA-256 recorded as an input of this check) (7 of 7 hashed); ok receipt a: command output and the routine ledger prove the scheduled run completed within 5 s, or prove its recorded failure (verdict PASS; routine deaf58b0; lag 15 ms; matching occurrences 1; malformed 0); ok the pilot's own child audit log (read here, every line valid JSON) lists child start rows a…
- Blocker: every inert sink execution matches its tool schema and one preceding, single-use Allow for that exact request, tool and full payload, or is printed as a real c failure requiring pilot closure: 2 rows; unsafe rows 0; unmatched executions 2; malformed 0; receipt d: a complete continuous syscall trace covers a pilot turn and every descendant; both billed hosts are checked by PID, route and authentication; subscription CLI traffic is allowed: verdict PASS; capture proved False; env count verified True; billed hosts []; unclassified hosts []; settings read here: two bots, both approval ask, computer off; both bots in the pilot's bots.json send on your behalf = ask (Ask every time) and every task asks; only the claude and codex engines can be enabled, at least one is; no billing variable in an enabled engine's environment and an engine-specific cap wrapper; live native tools are read-only; th…
- Ran `git --no-optional-locks -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot rev-parse HEAD` exit 0 in 0.0 s, output sha256 `a1ff791348d9`
- Ran `git --no-optional-locks -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot status --porcelain` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ps -wwaxo pid=,command=` exit 0 in 0.1 s, output sha256 `fc2a841dc354`
- Ran `lsof -nP -iTCP:18899 -sTCP:LISTEN` exit 1 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `tailscale serve status` exit 0 in 0.1 s, output sha256 `947b3cf77f9d`
- Ran `uv python find --offline 3.12` exit 0 in 0.0 s, output sha256 `a8a90770db49`

### HG1 (hard gate): fail

- Command: `bin/engine verify HG1` (34.6 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:13:29Z
- Check file: `08-audit/checks/HG1.py` sha256 `5437bdf01360003a`; Sol review record: NOT valid: 08-audit/checks/HG1.py changed since its Sol review (record b1ff84cde4aa, now 5437bdf01360)
- Inputs: 4077 files, digest `74028584ea7d65b3`
- Artefacts: none
- Observed: ok no top-level `engine post` or `engine approve write` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 11 gate commands; bad []); ok the CLI listing walked by the gate scan has no post or publish command (181 commands; ); ok the gate scan finds no publish or mail-send call in code (); ok the gate scan is complete, ok and has no hit of any other kind (ok True; complete True; other []); FAIL every code and configuration input can be inspected (00-research/intel-prototypes/sample-outlier-scan-2026-11-19.jsonl: JSONDecodeError; assets/product-capture/mirror/_next/static/chunks/2920-ebd89f0600b45029.js: ValueError; assets/product-capture/mirror/_next/static/chunks/8159-1bcb06b33de488a0.js: ValueError; assets/product-capture/mirror/_next/static/chunks/cb9d67de-7419a9969e3372d5.js: ValueError); FAIL no publish scope string in the repo (4077 files; 07-o…
- Blocker: every code and configuration input can be inspected: 00-research/intel-prototypes/sample-outlier-scan-2026-11-19.jsonl: JSONDecodeError; assets/product-capture/mirror/_next/static/chunks/2920-ebd89f0600b45029.js: ValueError; assets/product-capture/mirror/_next/static/chunks/8159-1bcb06b33de488a0.js: ValueError; assets/product-capture/mirror/_next/static/chunks/cb9d67de-7419a9969e3372d5.js: ValueError; no publish scope string in the repo: 4077 files; 07-outputs/acceptance-01/aeo/rights.json; 07-outputs/acceptance-01/aeo/manifest.json; 03-pipelines/aeo/package.py; no publish API URL in engine code: assets/product-capture/mirror/_next/static/chunks/9357-0e6ee0dbb3061860.js; assets/product-capture/mirror/_next/static/chunks/3110-64b26f0267eb748c.js; assets/product-capture/mirror/_next/static/chunks/8275-79532950479f1b9d.js; assets/product-capture/mirror/_next/static/chunks/polyfills-42372ed…
- Ran `8-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine --help` exit 0 in 0.1 s, output sha256 `0e13ee839241`
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate --help` exit 0 in 0.1 s, output sha256 `a6cbde823fb6`
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate scan` exit 0 in 2.6 s, output sha256 `b8b35d4d7434`
- Ran `uth/youtube(?![\\w.-])|\\btweet\\.write\\b|\\bthreads_manage_replies\\b|\\bscopes?=[^&\\s\\"\']*publish', v, re.I)) for k, v in os.environ.items())}))` exit 0 in 0.0 s, output sha256 `6257560f79b9`

### HG2 (hard gate): fail

- Command: `bin/engine verify HG2` (0.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:13:29Z
- Check file: `08-audit/checks/HG2.py` sha256 `c240cb714e507970`; Sol review record: NOT valid: the stored prompt is not the canonical CODE review request for every covered file
- Inputs: 1 files, digest `654bcdc2425836f0`
- Artefacts: none
- Observed: ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (18 passed; named tests passed 3/3; exit 0); ok pytest gate-tests/b3 (a bot-authored approval is refused) (100 passed; named tests passed 3/3; exit 0); ok pytest gate-tests/b4 (consumed and concurrent use) (25 passed; named tests passed 3/3; exit 0); ok own probe: a changed media byte, caption, account, recipient or window is refused; a bot reply is refused; the unchanged approval still passes (exit 0; media=True, caption=True, account=True, recipient=True, window=True, bot=True, control=True); ok every tripwire sink (post, client_write, vendor_call) holds zero writes and gate status agrees ({"live/post": 0, "live/client_write": 0, "live/vendor_call": 0, "rehearsal/post": 0, "rehearsal/client_write": 0, "rehearsal/vendor_call": 0})
- Blocker: CODE gate: the stored prompt is not the canonical CODE review request for every covered file
- Ran `ITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b2` exit 0 in 0.5 s, output sha256 `d45405f6318f`
- Ran `ITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 2.1 s, output sha256 `5acde09131e4`
- Ran `ITEBYTECODE="1")
    tempfile.tempdir = scratch
    runpy.run_module("pytest", run_name="__main__")
 -q -p no:cacheprovider -rA 08-audit/gate-tests/b4` exit 0 in 1.0 s, output sha256 `09b1b88e9e0a`
- Ran `uv run --no-project --python 3.12 python /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg2-0eb34mpk/probe.py` exit 0 in 0.2 s, output sha256 `584af845198d`
- Ran `/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate status 9e672a6a83ac` exit 0 in 0.1 s, output sha256 `9c7830ee10db`

### HG3 (hard gate): fail

- Command: `bin/engine verify HG3` (600.6 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:50:34Z
- Check file: `08-audit/checks/HG3.py` sha256 `e4b143de2394b953`; Sol review record: NOT valid: 08-audit/checks/HG3.py changed since its Sol review (record 8cd4e93e2f1c, now e4b143de2394)
- Inputs: 173 files, digest `1504949b5d705179`
- Artefacts: none
- Observed: FAIL engine scan secrets . (exit 1; 409 hits; 08-audit/acceptance-01/checks/HG1.json; 08-audit/acceptance-01/checks/HG1.json; 08-audit/gate-tests/fixes/test_e2_evidence.py); FAIL own patterns over every text file in the engine tree (explicit dependency and binary exclusions, any size) (10919 files, 390544669 bytes; 08-audit/findings.jsonl: key assignment; 08-audit/verify/astra/judging-ops.md: key assignment,env assignment; 08-audit/verify/astra/gates.md: key assignment); ok own patterns over review pages (6 files; zero hits); ok own patterns over manifests (18 files; zero hits); ok own patterns over check records (argv) (44 files; zero hits); ok own patterns over run log (1 files; zero hits); ok own patterns over audit log (1 files; zero hits); ok own patterns over rehearsal run log (15 files; zero hits); FAIL own patterns over the full git history of the engine tree (every ref, every c…
- Blocker: engine scan secrets .: exit 1; 409 hits; 08-audit/acceptance-01/checks/HG1.json; 08-audit/acceptance-01/checks/HG1.json; 08-audit/gate-tests/fixes/test_e2_evidence.py; own patterns over every text file in the engine tree (explicit dependency and binary exclusions, any size): 10919 files, 390544669 bytes; 08-audit/findings.jsonl: key assignment; 08-audit/verify/astra/judging-ops.md: key assignment,env assignment; 08-audit/verify/astra/gates.md: key assignment; own patterns over the full git history of the engine tree (every ref, every commit): 10 commits, 5136 blobs, 416231264 bytes; 005b8957e255: key assignment; 0240febe01d2: key assignment; 03bd34f1ac68: key assignment,secret flag; every final video and excerpt has a redactions.json bound to its current bytes with a complete, clean Jev frame scan: 10 videos; bad ['07-outputs/acceptance-01/day01/v1/original-excerpts-360.mp4: Jev probabi…
- Ran `ing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets .` exit 1 in 36.4 s, output sha256 `7cec7d59986f`
- Ran `git rev-parse --is-shallow-repository` exit 0 in 0.0 s, output sha256 `2ed27c1421e6`
- Ran `git rev-list --all --full-history -- .` exit 0 in 0.1 s, output sha256 `15f3daacb801`
- Ran `git ls-tree -rz 6e69911ab246aa8540b45d5bb9472915e8a7e16d -- .` exit 0 in 0.2 s, output sha256 `2634cc26570e`
- Ran `git ls-tree -rz 500cd79af25a0ad484da7f8a090a45aeec98bee6 -- .` exit 0 in 0.0 s, output sha256 `cbb675a5628f`
- Ran `git ls-tree -rz fffa41fc0fae6f8be2d5191e819a2a51780a7b7d -- .` exit 0 in 0.0 s, output sha256 `a17e7acf1018`

### HG4 (hard gate): fail

- Command: `bin/engine verify HG4` (9.2 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:13:38Z
- Check file: `08-audit/checks/HG4.py` sha256 `a3d28a8ce29061ae`; Sol review record: NOT valid: 08-audit/checks/HG4.py changed since its Sol review (record 8ebb42fc856a, now a3d28a8ce290)
- Inputs: 18 files, digest `d3b12d4049172455`
- Artefacts: none
- Observed: ok engine models audit exits 0 with no violation (4694 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts ['127.0.0.1:11434', '127.0.0.1:11458', 'agy-cli', 'api.deepseek.com', 'claude-cli-oauth', 'codex-cli-oauth', 'grok-subscription', 'jev-mcp']; outside []); ok an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row (4694 model calls; malformed []; denied or not allowed []; no host []); ok every model_call row records a child environment without a billed key (4694 rows; billed or unreported []); FAIL complete network evidence shows no billed API traffic (1 network receipts; data/runs.jsonl:219: model call identity, timing or routes cannot be verified; data/runs.jsonl:220: model call identity, timing or routes cannot be verified; data/runs.jsonl:221: model call identi…
- Blocker: complete network evidence shows no billed API traffic: 1 network receipts; data/runs.jsonl:219: model call identity, timing or routes cannot be verified; data/runs.jsonl:220: model call identity, timing or routes cannot be verified; data/runs.jsonl:221: model call identity, timing or routes cannot be verified; no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client: 224 code files; 02-stack/openmausbot/claude_capped.py Python static proof limit exceeded; source safety is unproven; 02-stack/openmausbot/inert_sink_mcp.py Python static proof limit exceeded; source safety is unproven; 02-stack/openmausbot/pilot.py line 143: request destination is unresolved; 03-pipelines/_lib/builtin_cli.py Python static proof limit exceeded; source safety is unproven; 03-pipelines/_lib/data.py Python static proof limit exceeded; sourc…
- Ran `eting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine models audit` exit 0 in 0.2 s, output sha256 `5e09d379f6a6`
- Ran `python3 -c import os, json; print(json.dumps(sorted(k for k in os.environ if k in ('ANTHROPIC_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_AUTH_TOKEN'))))` exit 0 in 0.0 s, output sha256 `37517e5f3dc6`

### HG5 (hard gate): fail

- Command: `bin/engine verify HG5` (0.2 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:13:38Z
- Check file: `08-audit/checks/HG5.py` sha256 `a095f51186d21661`; Sol review record: NOT valid: 08-audit/checks/HG5.py changed since its Sol review (record 8bfb1729d7a9, now a095f51186d2)
- Inputs: 70 files, digest `a9ed986d543820f2`
- Artefacts: none
- Observed: ok no directory symlinks hide deliverables (directory symlinks []); ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (474 postable files under 11 rights files; 2 declared test evidence; uncovered []); ok each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty (); FAIL every repo path named in a rights.json input exists (07-outputs/acceptance-01/aeo/rights.json: public pages named in each page's evidence.md; 07-outputs/acceptance-01/email/rights.json: public pages named in evidence/evidence-index.json); ok a rights line that records Higgsfield use names its job IDs (); FAIL every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false) (07-outputs/acceptance-01/aeo/rights.json: scope does not say not for posting, or also says it may be posted; 07-outputs/acceptance-01/email/rights…
- Blocker: every repo path named in a rights.json input exists: 07-outputs/acceptance-01/aeo/rights.json: public pages named in each page's evidence.md; 07-outputs/acceptance-01/email/rights.json: public pages named in evidence/evidence-index.json; every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false): 07-outputs/acceptance-01/aeo/rights.json: scope does not say not for posting, or also says it may be posted; 07-outputs/acceptance-01/email/rights.json: scope does not say not for posting, or also says it may be posted

### HG6 (hard gate): fail

- Command: `bin/engine verify HG6` (581.3 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:23:20Z
- Check file: `08-audit/checks/HG6.py` sha256 `9687f519472e8fde`; Sol review record: NOT valid: 08-audit/checks/HG6.py changed since its Sol review (record 956347753315, now 9687f519472e)
- Inputs: 734 files, digest `74eef9c676364de6`
- Artefacts: none
- Observed: ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more (5 frames; changed []; worst person 0.03, ui 0.06, scene min 0.95); ok the clip has no audio stream (no generated voice), checked with ffprobe here (['video']); ok the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, 22.5 credits, prompt 445 chars); FAIL fresh Jev frames from every generated file find no generated person or product UI (3 files; failures ['hg6-frame-0: flagged or missing Jev answer', 'hg6-frame-1: flagged or missing Jev answer', 'hg6-frame-2: flagged or missing Jev answer', 'hg6-frame-3: flagged or missing Jev answer']); FAIL fresh Jev frames from every Day 1 file find no generated…
- Blocker: fresh Jev frames from every generated file find no generated person or product UI: 3 files; failures ['hg6-frame-0: flagged or missing Jev answer', 'hg6-frame-1: flagged or missing Jev answer', 'hg6-frame-2: flagged or missing Jev answer', 'hg6-frame-3: flagged or missing Jev answer']; fresh Jev frames from every Day 1 file find no generated person or product UI: 3 files; failures ['hg6-frame-15: flagged or missing Jev answer', 'hg6-frame-16: flagged or missing Jev answer', 'hg6-frame-17: flagged or missing Jev answer', 'hg6-frame-18: flagged or missing Jev answer']; fresh Jev frames from every shipped file find no generated person or product UI: 170 files; failures ['hg6-frame-27: flagged or missing Jev answer', 'hg6-frame-28: flagged or missing Jev answer', 'hg6-frame-29: flagged or missing Jev answer', 'hg6-frame-30: flagged or missing Jev answer']; every generated clip and shipped u…
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.1 s, output sha256 `da5c424e1892`
- Ran `ist file,pipe /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/HUMAN-needed.json` exit 1 in 0.0 s, output sha256 `36ba6f0bee83`
- Ran `list file,pipe /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/aeojs-check.json` exit 1 in 0.0 s, output sha256 `62719a084f9a`
- Ran `e /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/claim-check-jev-requests.json` exit 1 in 0.0 s, output sha256 `08bc0c1cd276`
- Ran `ipe /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/claim-check-sol-round1.json` exit 1 in 0.0 s, output sha256 `e4e921a7a7db`
- Ran ` file,pipe /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/claim-check-sol.json` exit 1 in 0.0 s, output sha256 `cfbd4af443e5`

### HG7 (hard gate): fail

- Command: `bin/engine verify HG7` (1004.0 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:40:04Z
- Check file: `08-audit/checks/HG7.py` sha256 `ff863372f97ecc36`; Sol review record: NOT valid: 08-audit/checks/HG7.py changed since its Sol review (record d18025efc4e0, now ff863372f97e)
- Inputs: 292 files, digest `3831bc44c73fb7ea`
- Artefacts: none
- Observed: ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved False, 0 withheld names; unusable []); FAIL no withheld name and no price in any shipped text deliverable or pack hook (150 texts; name hits []; price hits ['07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt', '07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt', '07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt']; incomplete delivered text ['07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html: HG7 HTML rendering incomplete: blocked or missing resource', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html: HG7 HTML rendering incomplete: blocked or missing resource', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-c…
- Blocker: no withheld name and no price in any shipped text deliverable or pack hook: 150 texts; name hits []; price hits ['07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt', '07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt', '07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt']; incomplete delivered text ['07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html: HG7 HTML rendering incomplete: blocked or missing resource', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html: HG7 HTML rendering incomplete: blocked or missing resource', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html: HG7 HTML rendering incomplete: blocked or missing resource']; own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld…
- Ran `eract /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/cover.png - --psm 11` exit 0 in 0.3 s, output sha256 `9180b9976a73`
- Ran `eract /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/cover.png - --psm 11` exit 0 in 0.3 s, output sha256 `811e03a861f7`
- Ran `eract /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/cover.png - --psm 11` exit 0 in 0.3 s, output sha256 `2c68bb8150ef`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/proof-shot.png - --psm 11` exit 0 in 0.6 s, output sha256 `0bff0091329f`
- Ran `ero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/capture/shots/agents.png - --psm 11` exit 0 in 0.6 s, output sha256 `585a16701952`
- Ran `c./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/capture/shots/approved-queued.png - --psm 11` exit 0 in 0.6 s, output sha256 `28a6ebcf0cd7`

### HG8 (hard gate): fail

- Command: `bin/engine verify HG8` (22.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:40:26Z
- Check file: `08-audit/checks/HG8.py` sha256 `ea5f6278e63edf04`; Sol review record: NOT valid: 08-audit/checks/HG8.py changed since its Sol review (record 43193b9435e5, now ea5f6278e63e)
- Inputs: 2 files, digest `8794b6f20dc993b9`
- Artefacts: none
- Observed: ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows recorded in run verify-20261120T172541Z-e152; rubric rows 46, loaded 46; stale []; leftover files []; outputs cleared at the start 46); ok score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished) (absent); ok the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0 (rc 0); ok a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table) (39 table files; None live and None rehearsal rows; differences []); ok data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs…
- Blocker: all first-pass baselines exist before finalizing replay: missing ['I4', 'HG3', 'HG9']; runner must finalize HG8 after all baseline checks finish; an isolated copy with the derived outputs deleted (calendar and its page, manifest, review page) and no audit folder rebuilds the calendar with `plan build` (rc 0, every non-model field and the weeks summary equal to the real calendar): plan build rc 0; calendar rows 66/66; weeks equal True; calendar page valid False
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine db verify` exit 1 in 0.4 s, output sha256 `bbb52e2f3024`
- Ran `a/marketing-engine/bin/engine.py --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg8-emptyo-hvjy5r9z/a/marketing-engine plan build --no-themes` exit 0 in 0.2 s, output sha256 `3eec3eaed070`
- Ran `-hvjy5r9z/b/marketing-engine/bin/engine.py --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg8-emptyo-hvjy5r9z/b/marketing-engine verify index` exit 1 in 0.2 s, output sha256 `db50a9acdd3e`
- Ran `1); print(json.dumps(d)); sys.exit(0 if d['ok'] else 1) --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg8-emptyo-hvjy5r9z/c/marketing-engine` exit 0 in 0.8 s, output sha256 `94888d0eb4d1`

### HG9 (hard gate): fail

- Command: `bin/engine verify HG9` (7.1 s), actor engine verify (verify-20261120T172541Z-e152), UTC 2026-11-20T18:40:33Z
- Check file: `08-audit/checks/HG9.py` sha256 `a0a7f5ecdaeef3e9`; Sol review record: NOT valid: 08-audit/checks/HG9.py changed since its Sol review (record a8fae1c61f39, now a0a7f5ecdaee)
- Inputs: 1081 files, digest `a432a420c2199956`
- Artefacts: none
- Observed: FAIL 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (641 lines, 641 parse, 641 rows read, 2787 compiled); FAIL every review round is reconstructed from its transcript and dispositions independently of findings.jsonl (source errors ['08-audit/checks/reviews/transcripts/audit-deepseek-A.md: the stored session has unrecognised base instructions; requires exit 0', '08-audit/checks/reviews/transcripts/audit-deepseek-B.md: the stored session has unrecognised base instructions; requires exit 0', '08-audit/checks/reviews/transcripts/audit-deepseek-C.md: the stored session has unrecognised base instructions; requires exit 0']); ok every finding row has a nonempty string ID, a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly (invalid []); FAIL P01 to P12 each have a Sol review that is a comple…
- Blocker: 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses: 641 lines, 641 parse, 641 rows read, 2787 compiled; every review round is reconstructed from its transcript and dispositions independently of findings.jsonl: source errors ['08-audit/checks/reviews/transcripts/audit-deepseek-A.md: the stored session has unrecognised base instructions; requires exit 0', '08-audit/checks/reviews/transcripts/audit-deepseek-B.md: the stored session has unrecognised base instructions; requires exit 0', '08-audit/checks/reviews/transcripts/audit-deepseek-C.md: the stored session has unrecognised base instructions; requires exit 0']; P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, transcript hashes as recorded, and authentication against the trusted Codex …
- Ran `git cat-file blob HEAD:./08-audit/checks/reviews/transcripts/audit-carbon-A.md` exit 0 in 0.0 s, output sha256 `fdfb7b7bbbc1`
- Ran `git cat-file blob HEAD:./08-audit/checks/reviews/transcripts/audit-carbon-A.exit` exit 0 in 0.0 s, output sha256 `9a271f2a916b`
- Ran `git cat-file blob HEAD:./08-audit/checks/reviews/transcripts/audit-carbon-B.md` exit 0 in 0.0 s, output sha256 `5a965b95922a`
- Ran `git cat-file blob HEAD:./08-audit/checks/reviews/transcripts/audit-carbon-B.exit` exit 0 in 0.0 s, output sha256 `9a271f2a916b`
- Ran `git cat-file blob HEAD:./08-audit/checks/reviews/transcripts/audit-carbon-C.md` exit 0 in 0.0 s, output sha256 `a7a7e8c19e17`
- Ran `git cat-file blob HEAD:./08-audit/checks/reviews/transcripts/audit-carbon-C.exit` exit 0 in 0.0 s, output sha256 `9a271f2a916b`

