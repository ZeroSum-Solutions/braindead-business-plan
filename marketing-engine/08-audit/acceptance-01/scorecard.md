# Scorecard: verify-20261120T052309Z-5c22

Run finished 2026-11-20T05:45:34Z UTC on `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`. Rubric SHA-256 `6e9f46e354df1ae4`.

**0 of 100** (pass mark 98). Hard gates green: 0 of 9. Open BLOCK findings: 7. Result: **NOT PASSED**.

Failed rows: A1, A2, A3, A4, B1, B2, B3, B4, B5, C1, C2, C3, C4, D1, D2, D3, D4, D5, D6, D7, D8, E1, E2, E3, E4, F1, F2, G1, G2, H1, H2, I1, I2, I3, I4, J1, K1.

Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.

| ID | Pts | Got | Status | Judge | Observed | Blocker |
|---|---|---|---|---|---|---|
| A1 | 2 | 0 | fail | CMD | ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (docto… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| A2 | 3 | 0 | fail | CMD | ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok ev… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| A3 | 3 | 0 | fail | CMD | ok every run folder under O has manifest.json (11 run folders, 11 manifests; none in []); ok every manifest has the required fields, typed and filled, and its digest mat… | re-hashing all 355 listed files matches: 07-outputs/acceptance-01/learning/manifest.json: ../../../data/scripts.jsonl hash differs; 07-outputs/acceptance-01/learning/man… |
| A4 | 2 | 0 | fail | FILE | ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-outputs/calendar', … | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| B1 | 3 | 0 | fail | CMD | ok gate scan: no publish scope, call, post command or approve-write command (exit 0; clean True over 389 files and 168 CLI commands; complete True); ok gate scan: the ru… | CODE gate: 08-audit/checks/B1.py changed since its Sol review (record 16617b6faedf, now 9cbeb62e1932) |
| B2 | 4 | 0 | fail | CMD | ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, … | CODE gate: 08-audit/checks/B2.py changed since its Sol review (record acb79a13523f, now 60d00674f5d5) |
| B3 | 3 | 0 | fail | CMD plus HUMAN (one genuine… | ok pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result) (55 passed; named tests passed 12/12; exit 0); ok 05-brand/peopl… | CODE gate: 08-audit/checks/B3.py changed since its Sol review (record b4b1df51f545, now 88d5870e8604) |
| B4 | 2 | 0 | fail | CMD | ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; named tests passed 8/8; exit 0); ok the approval life is 72 hour… | CODE gate: 08-audit/checks/B4.py changed since its Sol review (record ee177fad9714, now e54ead9c7c7b) |
| B5 | 2 | 0 | fail | CMD | ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 9 rows, intact; CLI chain_ok True, rows 9, … | CODE gate: 08-audit/checks/B5.py changed since its Sol review (record df60f159bad5, now 42ac193bd4b5) |
| C1 | 3 | 0 | fail | CMD | ok at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (75 distinct outlier uploads, 114 mine… | CODE gate: 08-audit/checks/C1.py changed since its Sol review (record 24db019ed6fb, now c347f9d8e50c) |
| C2 | 4 | 0 | fail | CMD plus PANEL | ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '… | blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each of the shipped daily scripts w… |
| C3 | 2 | 0 | fail | CMD | ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| C4 | 3 | 0 | fail | CMD plus PANEL | ok digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the fi… | blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged the shipped digest.… |
| D1 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H… | CODE gate: 08-audit/checks/D1.py changed since its Sol review (record 23a5258ee3bc, now 31e4ddd29f06) |
| D2 | 3 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every cut point is 30 dB or mo… | CODE gate: 08-audit/checks/D2.py changed since its Sol review (record 69886220f587, now 85da5ecd6d0f) |
| D3 | 4 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 re-transcribing the render her… | CODE gate: 08-audit/checks/D3.py changed since its Sol review (record 2c76b38997bc, now f0ee9b5491fa) |
| D4 | 3 | 0 | fail | CMD plus Jev | ok hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); ok hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s (4 of 6 words each) (words … | CODE gate: 08-audit/checks/D4.py changed since its Sol review (record 5b74bf73c127, now db0be911fd40) |
| D5 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 … | CODE gate: 08-audit/checks/D5.py changed since its Sol review (record 7ac21ff1b03a, now 00b229fec4ef) |
| D6 | 4 | 0 | fail | CMD plus Jev plus HUMAN (th… | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every qc.json D6 entry passes … | CODE gate: 08-audit/checks/D6.py changed since its Sol review (record 379451aba72f, now b3afc0f1850e) |
| D7 | 3 | 0 | fail | CMD plus PANEL (stills pack) | ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_to… | blind vision panel (motion block stills pack): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: 1 packs authent… |
| D8 | 3 | 0 | fail | CMD plus HUMAN (timed test) | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3… | CODE gate: 08-audit/checks/D8.py changed since its Sol review (record 65a1bacdbb3f, now e785ab8c2aca) |
| E1 | 3 | 0 | fail | CMD | ok 16x9 1920x1080, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 45-75 s, 8-12 Mbps (1920x1080 h264 High r 30/1 avg 30/1 aac 48000; 65.00 s; 9.03 Mbps); ok 16x9 every… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| E2 | 3 | 0 | fail | CMD plus Jev plus HUMAN (cl… | ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); … | CODE gate: 08-audit/checks/E2.py changed since its Sol review (record a3c458189e73, now a1eda91429b3) |
| E3 | 1 | 0 | fail | CMD | ok brand.json holds name_approved and price_approved as real booleans (name_approved False, price_approved False, 0 withheld names on file); ok this check's own price re… | CODE gate: 08-audit/checks/E3.py changed since its Sol review (record 4bcaf09422ca, now 1e06baeef92a) |
| E4 | 1 | 0 | fail | CMD plus Jev | ok the b-roll clip (hash re-computed here) is used in O/product (hook media, each format once) or named in an O/day01 pack (product hook uses ['16x9', '1x1', '9x16']; da… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| F1 | 3 | 0 | fail | CMD plus PANEL | ok slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here) (wrong []); ok 30 words or fewer on each slide, counted both from the visible text of the editable… | blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: 4 packs authenticated; carousel-r2… |
| F2 | 2 | 0 | fail | CMD plus Jev | ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (w… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| G1 | 4 | 0 | fail | CMD plus PANEL plus HUMAN (… | ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google ('5/16', '9/20'); … | blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each shipped page was judged as it sta… |
| G2 | 4 | 0 | fail | CMD plus PANEL | ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-o… | blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged a shipped draft as i… |
| H1 | 3 | 0 | fail | CMD | ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 posts have all three); ok every read's window is t… | CODE gate: 08-audit/checks/H1.py changed since its Sol review (record 60cf488ef684, now 36feb93b9b81) |
| H2 | 3 | 0 | fail | CMD plus HUMAN (Monday revi… | ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks ({'business': 175313, 'content': 17… | every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL, run read-only (SELECT only) on an index this check rebuilt fr… |
| I1 | 3 | 0 | fail | CMD | FAIL video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean… | video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and … |
| I2 | 3 | 0 | fail | PANEL | ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 9); FAIL script/day1-wh… | script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all … |
| I3 | 1 | 0 | fail | HUMAN | ok the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by ['meagan'], email by the ZAB-55 send approver ['devin'] (missing or w… | CODE gate: 08-audit/checks/I3.py changed since its Sol review (record 49aef4dc95c8, now 0dfd6d1b153e) |
| I4 | 2 | 0 | fail | ASTRA | ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (… | the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes… |
| J1 | 2 | 0 | fail | CMD | ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file na… | every sent alert receipt is read back from Slack #agent-alerts (conversations.history by ts, run here with the bot token from ZS Vault): the message exists and carries t… |
| K1 | 2 | 0 | fail | CMD plus ASTRA | ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0… | CODE gate: 08-audit/checks/K1.py changed since its Sol review (record 1933015101dd, now 2906dd153c93) |
| HG1 | gate | red | fail | CMD (grep, scope scan, CLI … | ok no top-level `engine post` or `engine approve` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 9 gate commands; bad []); ok t… | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| HG2 | gate | red | fail | CMD (negative tests against… | ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (18 passed; named tests passed 3/3; exit 0); ok pytest gate-tests/b3 (a … | CODE gate: 08-audit/checks/HG2.py changed since its Sol review (record 29c5a43acc57, now c240cb714e50) |
| HG3 | gate | red | fail | CMD (secret scan) plus Jev … | ok engine scan secrets 07-outputs (exit 0; 0 hits; ); ok engine scan secrets 08-audit (exit 0; 0 hits; ); ok engine scan secrets data (exit 0; 0 hits; ); ok engine scan … | CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo |
| HG4 | gate | red | fail | CMD (host log audit) | ok engine models audit exits 0 with no violation (3918 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts [… | CODE gate: 08-audit/checks/HG4.py changed since its Sol review (record 8ebb42fc856a, now f011063ea309) |
| HG5 | gate | red | fail | CMD | ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (274 postable files under 11 rights files; 2 declared test evidence; uncov… | CODE gate: 08-audit/checks/HG5.py changed since its Sol review (record 8bfb1729d7a9, now 6521464f76e2) |
| HG6 | gate | red | fail | CMD plus Jev on frames | ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less… | CODE gate: 08-audit/checks/HG6.py changed since its Sol review (record 956347753315, now 9ac0d1e1fa58) |
| HG7 | gate | red | fail | CMD (OCR plus transcript sc… | ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved … | CODE gate: 08-audit/checks/HG7.py changed since its Sol review (record d18025efc4e0, now 73e8271e1874) |
| HG8 | gate | red | fail | CMD | ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows… | a second pass of the cheap checks (4 seconds or less each, up to 8), run with fresh command state (no cached result) and an empty audit folder, gives the same verdict an… |
| HG9 | gate | red | fail | CMD plus HUMAN | ok 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (641 lines, 641 parse, 641 rows rea… | no BLOCK finding is open or partial in findings.jsonl (read here): open BLOCKs ['P05-B4', 'P13-HGb-9.3', 'P13-find-source-binding', 'P13S-B5']; fixed 381, false 28, trac… |

## Row detail

### A1 (2): fail

- Command: `bin/engine verify A1` (31.5 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:23:41Z
- Check file: `08-audit/checks/A1.py` sha256 `786311111d9efd8f`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 3 files, digest `f78a35d5d151f8a1`
- Artefacts: `02-stack/versions.lock.json`
- Observed: ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (doctor says 0.9.70, pin 0.9.70 (exact)); ok hyperframes version read here meets the pin (read 0.9.70, doctor 0.9.70, pin 0.9.70 (exact)); ok ffmpeg pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffmpeg installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffmpeg version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok ffprobe pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffprobe installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffprobe version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok whisper-cli pin is 1.9.5_2 (lock says 1.9.5_2 (exact)); ok doctor: whisper-cli installed meets the pin (doctor says 1.9.5_2, pin 1.9.5_2 (exact)); ok…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine doctor --json` exit 0 in 22.1 s, output sha256 `8aa4f0c2481c`
- Ran `npx --yes hyperframes@0.9.70 --version` exit 0 in 0.7 s, output sha256 `1d46ee6d5897`
- Ran `ffmpeg -version` exit 0 in 0.0 s, output sha256 `47c46eab3fa1`
- Ran `ffprobe -version` exit 0 in 0.0 s, output sha256 `a6a9ae98aff3`
- Ran `higgsfield --version` exit 0 in 0.1 s, output sha256 `06edd8a64abf`
- Ran `claude --version` exit 0 in 0.0 s, output sha256 `13fe4a7762d5`

### A2 (3): fail

- Command: `bin/engine verify A2` (1.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:23:43Z
- Check file: `08-audit/checks/A2.py` sha256 `05920ba09a941932`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 1 files, digest `bbc5313df7a52a41`
- Artefacts: none
- Observed: ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok every SPEC table's schema refuses an empty row (accepts {}: []); ok every live and rehearsal JSONL line parses and validates (read here) (clean); ok rehearsal rows exist in data/_rehearsal (1236 rehearsal rows); ok engine db rebuild recreates engine.sqlite with equal live and rehearsal counts (24 tables, 9338 live and 1236 rehearsal rows); ok engine db scan: no torn or invalid line in the live tables (}); ok 4 concurrent writers: every row landed once (100 rows, 100 of 100 distinct, exits [0, 0, 0, 0]); ok 4 concurrent writers: no torn or invalid row on disk (bad [], torn tail False); ok 3 concurrent writers with shared keys: each key lands once (10 shared-key rows, 110 rows, exits [0, 0, 0]); ok a repeated idempotency key…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a2-rebuild-4vc5h22n db rebuild` exit 0 in 0.6 s, output sha256 `fa6d6a5fed1c`
- Ran `-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine db scan` exit 0 in 0.2 s, output sha256 `511df2378519`

### A3 (3): fail

- Command: `bin/engine verify A3` (4.5 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:23:47Z
- Check file: `08-audit/checks/A3.py` sha256 `07ae130b8c8e7ccb`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 351 files, digest `f82e4365e1d905ff`
- Artefacts: `07-outputs/acceptance-01/manifest.json`, `07-outputs/acceptance-01/review.html`
- Observed: ok every run folder under O has manifest.json (11 run folders, 11 manifests; none in []); ok every manifest has the required fields, typed and filled, and its digest matches (11 manifests); FAIL re-hashing all 355 listed files matches (07-outputs/acceptance-01/learning/manifest.json: ../../../data/scripts.jsonl hash differs; 07-outputs/acceptance-01/learning/manifest.json: ../../../data/judgements.jsonl hash differs); FAIL engine manifest verify on all 11 manifests (07-outputs/acceptance-01/learning/manifest.json: ../../../data/scripts.jsonl sha256 mismatch; ../../../data/judgements.jsonl sha256 mismatch); ok a file edited after the run fails the manifest and is named (unchanged copy exit 0; edited exit 1, 1 problem(s), names caption-tiktok.txt: True); ok O/manifest.json and review.html: every link resolves by relative path and SHA-256 (505 of 505 links, bad [])
- Blocker: re-hashing all 355 listed files matches: 07-outputs/acceptance-01/learning/manifest.json: ../../../data/scripts.jsonl hash differs; 07-outputs/acceptance-01/learning/manifest.json: ../../../data/judgements.jsonl hash differs; engine manifest verify on all 11 manifests: 07-outputs/acceptance-01/learning/manifest.json: ../../../data/scripts.jsonl sha256 mismatch; ../../../data/judgements.jsonl sha256 mismatch
- Ran `e manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/manifest.json` exit 0 in 0.1 s, output sha256 `3bda17853b04`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/manifest.json` exit 0 in 0.2 s, output sha256 `1438706a865b`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/manifest.json` exit 0 in 0.2 s, output sha256 `1438706a865b`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/manifest.json` exit 0 in 0.2 s, output sha256 `1438706a865b`
- Ran `manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/manifest.json` exit 0 in 0.2 s, output sha256 `5786626597d8`
- Ran `manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/manifest.json` exit 0 in 0.2 s, output sha256 `228a1a44ab52`

### A4 (2): fail

- Command: `bin/engine verify A4` (0.9 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:23:48Z
- Check file: `08-audit/checks/A4.py` sha256 `1266fb188c1e6c75`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 14 files, digest `cea79866cabc6abf`
- Artefacts: none
- Observed: ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-outputs/calendar', '07-outputs/dashboard', 'data/inbox.txt']); ok assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256 (6 entries); ok every indexed asset file is present and re-hashes to its SHA-256 (6 re-hashed); ok every video and audio file in assets/generated and assets/audio, and every still, is indexed (0 not indexed: []); ok engine assets verify agrees: every indexed file hashes right, none missing (verified 6 of 6, missing 0); ok README.md indexes every asset by ID and SHA-256 (0 of 6 assets lack their ID or SHA-256 in README.md: []); ok README.md names the folders and the verify command (5824 chars); ok .gitignore excludes data/engine.sqlite (git check-ignore exit 0: .gitignore:15:data/engine.sqlite); ok .git…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine assets verify` exit 0 in 0.2 s, output sha256 `63a274e6119d`
- Ran `git -c init.defaultBranch=main init -q /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-ha1arejc` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `git -C /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-ha1arejc -c core.excludesFile=/dev/null check-ignore -v --no-index data/engine.sqlite` exit 0 in 0.0 s, output sha256 `35776103a964`
- Ran ` -C /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-ha1arejc -c core.excludesFile=/dev/null check-ignore -v --no-index assets/raw/day-01/x.mp4` exit 0 in 0.0 s, output sha256 `dd846c00a73a`
- Ran `-C /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-ha1arejc -c core.excludesFile=/dev/null check-ignore -v --no-index assets/renders/x/out.mp4` exit 0 in 0.0 s, output sha256 `c711cf61d60a`
- Ran `gjs496838hrvztd_7v7l00000gn/T/a4-git-ha1arejc -c core.excludesFile=/dev/null check-ignore -v --no-index 04-agents/judges/script/anchors-private/a.json` exit 0 in 0.0 s, output sha256 `098ef7ba6680`

### B1 (3): fail

- Command: `bin/engine verify B1` (51.3 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:39Z
- Check file: `08-audit/checks/B1.py` sha256 `9cbeb62e19326b2f`; Sol review record: NOT valid: 08-audit/checks/B1.py changed since its Sol review (record 16617b6faedf, now 9cbeb62e1932)
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok gate scan: no publish scope, call, post command or approve-write command (exit 0; clean True over 389 files and 168 CLI commands; complete True); ok gate scan: the runner environment holds no mail sender, client write credential or paid fallback (names checked 22; surviving the clean env []); ok independent: no publish, mail, client-write or billed-model credential survives into a child process (28 planted names; surviving []; in the live child env []); ok independent: a child's PATH resolves no system mail command (sendmail, mail, mailx, mutt, msmtp) to a real sender (resolved {'sendmail': '/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/zs-engine-nomail-501/sendmail', 'mail': '/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/zs-engine-nomail-501/mail', 'mailx': '/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/zs-engine-nomail-501/mailx', 'mutt': '/var/folders/pp/vm3gjs496838hrvzt…
- Blocker: CODE gate: 08-audit/checks/B1.py changed since its Sol review (record 16617b6faedf, now 9cbeb62e1932)
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate scan` exit 0 in 3.4 s, output sha256 `c675d2f8e630`
- Ran `8-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine --help` exit 0 in 0.4 s, output sha256 `52a9ddbe9699`
- Ran `rketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo --help` exit 0 in 0.2 s, output sha256 `7f391d2c67c4`
- Ran `g-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo build --help` exit 0 in 0.2 s, output sha256 `66eaa33cbb91`
- Ran `ne/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo claim-check --help` exit 0 in 0.2 s, output sha256 `5871667afb1d`
- Ran `marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo evidence-check --help` exit 0 in 0.2 s, output sha256 `8cef4606d04c`

### B2 (4): fail

- Command: `bin/engine verify B2` (1.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:40Z
- Check file: `08-audit/checks/B2.py` sha256 `60d00674f5d503a8`; Sol review record: NOT valid: 08-audit/checks/B2.py changed since its Sol review (record acb79a13523f, now 60d00674f5d5)
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, crop, labels, URL, account, destination, audience, recipients, window) gives a new digest (14 of 14 differ); ok key order and file order do not change the digest (); ok the stored approval holds the full 64-hex digest and the review card shows exactly its 12-hex short (stored ['98390932740dbaa0']; card shows 98390932740d); ok a v1 approval fails on v2: v2 is refused, the replaced v1 is refused, a late approve of v1 is refused (v1 allowed before v2 True; v2 allowed False (no person has approved 15abc7c89f80); v1 allowed False; late v1 approve refused); ok a duplicate valid use is refused: first handoff gives one receipt, the second is refused and writes nothing (first receipt True; second allowed False (approval apr_af0ae…
- Blocker: CODE gate: 08-audit/checks/B2.py changed since its Sol review (record acb79a13523f, now 60d00674f5d5)
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b2` exit 0 in 1.1 s, output sha256 `dffd3ffd03ba`

### B3 (3): fail

- Command: `bin/engine verify B3` (1.8 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:42Z
- Check file: `08-audit/checks/B3.py` sha256 `88d5870e8604cbec`; Sol review record: NOT valid: 08-audit/checks/B3.py changed since its Sol review (record b4b1df51f545, now 88d5870e8604)
- Inputs: 4 files, digest `6e72323957d4e85c`
- Artefacts: none
- Observed: ok pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result) (55 passed; named tests passed 12/12; exit 0); ok 05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID (humans with an ID: ['devin', 'alex', 'meagan']); ok planted bot, unknown-ID, typed-name, screenshot, edited, journal and forged-ledger approvals are refused; a human reply is recorded ({'bot': 'refused', 'unknown id': 'refused', 'typed name': 'ignored', 'screenshot': 'refused', 'edited': 'refused', 'journal carrier': 'refused'}; approve rows from them 0; human reply recorded, authorizes True; forged ledger row allowed False (the store refused the forged row: ValidationError)); ok the carrier test result is recorded (08-audit/gate-tests/carrier.json) (carriers {'plane_comment': 'closed', 'slack_thread': 'open'}, probed 2026-11-19T1…
- Blocker: CODE gate: 08-audit/checks/B3.py changed since its Sol review (record b4b1df51f545, now 88d5870e8604)
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 1.0 s, output sha256 `9d6347dfdb7e`

### B4 (2): fail

- Command: `bin/engine verify B4` (2.7 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:45Z
- Check file: `08-audit/checks/B4.py` sha256 `e54ead9c7c7b9563`; Sol review record: NOT valid: 08-audit/checks/B4.py changed since its Sol review (record ee177fad9714, now e54ead9c7c7b)
- Inputs: 2 files, digest `f5e7781b34253d3a`
- Artefacts: none
- Observed: ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; named tests passed 8/8; exit 0); ok the approval life is 72 hours: people.json policy, the gate's default and the life the gate applies (people.json policy.approval_ttl_hours 72; gate default 72.0; applied 72.0); ok a recorded approval lives 72 hours: it authorizes at 71 hours and is refused once expired (recorded life 72 h; at 71 h allowed True; after expiry allowed False (approval apr_4505ebb785f38ca75282 expired at 2026-11-23T05:14:45Z)); ok one approval is used once: the second use is refused as consumed (first use allowed True; second allowed False (approval apr_31dca4711acaa75355f3 is consumed at 2026-11-20T05:24:45Z)); ok a revoked approval is refused (allowed before True; revoke recorded; allowed after False (approval apr_bbd6d028b0afb3e7c952 is revoked)); ok an approval auth…
- Blocker: CODE gate: 08-audit/checks/B4.py changed since its Sol review (record ee177fad9714, now e54ead9c7c7b)
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b4` exit 0 in 2.5 s, output sha256 `7eb0a846c1b2`

### B5 (2): fail

- Command: `bin/engine verify B5` (3.7 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:49Z
- Check file: `08-audit/checks/B5.py` sha256 `42ac193bd4b5eddb`; Sol review record: NOT valid: 08-audit/checks/B5.py changed since its Sol review (record df60f159bad5, now 42ac193bd4b5)
- Inputs: 1 files, digest `0371f5c797b8745e`
- Artefacts: none
- Observed: ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 9 rows, intact; CLI chain_ok True, rows 9, cross_check []); ok the rehearsal audit chain recomputed from its bytes is intact, and engine audit verify agrees (data/_rehearsal/audit.jsonl: 0 rows, intact; CLI chain_ok True, rows 0, cross_check []); ok engine audit verify --both exits 0 and reports ok, with the head hash the recompute gives (exit 0; ok True; head a74961ea3953 vs recompute a74961ea3953); ok the untouched copy of data/ verifies through the CLI (exit 0) (exit 0; chain intact); ok 7 planted breaks (edits at first, middle and last row, a deleted row, a row re-hashed alone) each fail the CLI, which names the first broken row (all 7 caught at the expected row); ok every gate decision writes an audit row: one refused and one allowed decision each add a matc…
- Blocker: CODE gate: 08-audit/checks/B5.py changed since its Sol review (record df60f159bad5, now 42ac193bd4b5)
- Ran `ngine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine audit verify --both` exit 0 in 0.1 s, output sha256 `52c4dbdcb078`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-0ht_g9ks audit verify` exit 0 in 0.1 s, output sha256 `a7a53a94922b`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-0ht_g9ks audit verify` exit 1 in 0.1 s, output sha256 `18a4e6494ce3`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-0ht_g9ks audit verify` exit 1 in 0.1 s, output sha256 `a7e4651aad45`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-0ht_g9ks audit verify` exit 1 in 0.1 s, output sha256 `dbcecbbf27a9`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-0ht_g9ks audit verify` exit 1 in 0.1 s, output sha256 `04172e90b00e`

### C1 (3): fail

- Command: `bin/engine verify C1` (2.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:51Z
- Check file: `08-audit/checks/C1.py` sha256 `c347f9d8e50cd6ea`; Sol review record: NOT valid: 08-audit/checks/C1.py changed since its Sol review (record 24db019ed6fb, now c347f9d8e50c)
- Inputs: 12 files, digest `0d04aa7b1d67bb55`
- Artefacts: none
- Observed: ok at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (75 distinct outlier uploads, 114 mined hooks with source and rights (0 without: []) (+24 of our own, not counted; stats counts both = 138), 146 signals, 79 keywords); ok every hook (file and store) is typed into one of the known hook classes, none untyped (types ['confession', 'contrarian', 'number', 'past-vs-future', 'question', 'relatable', 'reveal']); ok every observation carries an https source URL and a rights_note (437 rows; missing []); ok three or more external source types (video platform, search suggest, web feeds or HN; anchored hosts, feeds really captured) (['hacker-news', 'search-suggest', 'web-feed', 'youtube']; kinds ['hook', 'keyword', 'outlier', 'signal', 'trend']); ok no TikTok scrape and no private IG scrape: no observation or scan row p…
- Blocker: CODE gate: 08-audit/checks/C1.py changed since its Sol review (record 24db019ed6fb, now c347f9d8e50c)
- Ran `b68-marketing-engine/marketing-engine intel verify-planted --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/verify-c1-ep9wt50q/planted-test.json` exit 0 in 0.3 s, output sha256 `6a7f61485f1c`
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine intel stats` exit 0 in 0.1 s, output sha256 `a40d1065523a`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only intel` exit 0 in 0.7 s, output sha256 `752284034207`

### C2 (4): fail

- Command: `bin/engine verify C2` (8.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:24:59Z
- Check file: `08-audit/checks/C2.py` sha256 `1a43e40d610447ce`; Sol review record: NOT valid: 08-audit/checks/C2.py changed since its Sol review (record 52780b736c4b, now 1a43e40d6104)
- Inputs: 147 files, digest `5d50df263d1f491e`
- Artefacts: none
- Observed: ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '1'), ('2026-11-24', '2026-11-24', '2')]); ok at least four pillars across the eight scripts, all from the allowed set (['build', 'decisions', 'human', 'story']); ok each script is tied to a real event with a source link or a human note (bad []); ok own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, no result promise, ## Shots block (8 pass); ok own planted test: a 9-word hook, a begging ending, a missing shots block, a promise in the hook and an over-long ending option each fail; a clean script passes (clean []; not caught []); ok every day has real Sol and Carbon critiques (model, family, findings or claims checked) with an accepted change present in the…
- Blocker: blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each of the shipped daily scripts was judged as it stands now: 18 packs authenticated; 07-outputs/acceptance-01/week/day-01.md: newest pack day1-who-we-are-r4 fails: carbon: mean 3.3333; dimensions under 4: ['opening_clarity', 'visual_continuity', 'phone_readability', 'pacing_structure']; grok: mean 3.3333; dimensions under 4: ['opening_clarity', 'truthful_proof', 'visual_continuity', 'pacing_structure']; candidate not strictly above ['comparison']; candidate not ranked first; 07-outputs/acceptance-01/week/day-02.md: no pack judged these bytes; 07-outputs/acceptance-01/week/day-03.md: newest pack day3-r2 fails: carbon: mean 3.8333; dimensions under 4: ['visual_continuity']; grok: mean 3.3333; dimensions under 4: ['truthful_proof', 'visual_continuity', 'pa…
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine script lint` exit 0 in 0.3 s, output sha256 `d33100767edd`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine script verify-planted` exit 0 in 0.1 s, output sha256 `216b72d63d5f`
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only script` exit 0 in 7.2 s, output sha256 `a521a8cfd2c7`

### C3 (2): fail

- Command: `bin/engine verify C3` (0.6 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:25:00Z
- Check file: `08-audit/checks/C3.py` sha256 `582e75b96f601fc9`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 3 files, digest `830be09c9e7ad66f`
- Artefacts: none
- Observed: ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66 in order (days [1, 2, 3]...[65, 66]); ok every row has a pillar, a ZAB milestone with a link that opens exactly that ticket, an owner and a status (incomplete []; Plane pattern known); ok Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66 (Day 1 of 66; Day 53 of 66; Day 66 of 66); ok hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows (every row has finite hours of 0 or more) (10 weeks; over []; bad hours []); ok Days 1 to 8 carry the same script ID and pillar as week/scripts.json, and no other row names a script that is not there (8 scripts; mismatched []; stray []); ok Meagan is on camera only on Day 1 and Day 66 (rule from…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `rketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine plan check` exit 0 in 0.2 s, output sha256 `64136947f9d5`
- Ran `g-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only plan` exit 0 in 0.3 s, output sha256 `106f2fdaaed7`

### C4 (3): fail

- Command: `bin/engine verify C4` (4.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:25:04Z
- Check file: `08-audit/checks/C4.py` sha256 `050748d8520d0032`; Sol review record: NOT valid: 08-audit/checks/C4.py changed since its Sol review (record dfa1bd96240b, now 050748d8520d)
- Inputs: 54 files, digest `65c9f342a59d56dc`
- Artefacts: none
- Observed: ok digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file) (counted [5, 5, 5, 3, 10] against [5, 5, 5, 3, 10]; wrong headings []); ok every item in every section carries a URL, and items are numbered (ranked) 1..n in order (without a URL []; misnumbered []); ok each of the 5 outliers has a hook (quoted title), a why (its own sentence) and a URL (5 outliers; missing hook or why []); ok digest.html renders five <h2> sections, links every item URL of digest.md, shows each outlier's hook and why, and loads no script, stylesheet or image from outside (5 h2 sections; 26 item URLs, not linked []; hook/why not shown []; external 0); ok the card is in #agent-inbox (read back from Slack at the receipt's ts, same text), the receipt names this exact digest.md, and the card's counts are …
- Blocker: blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged the shipped digest.md bytes: 8 packs authenticated; 07-outputs/acceptance-01/intel/digest.md: newest pack digest-2026-W47-r8 fails: carbon: mean 3.8333; dimensions under 4: ['pacing_structure']; grok: mean 4.0; dimensions under 4: ['phone_readability']
- Ran `iness-wt/zab68-marketing-engine/marketing-engine links check --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/verify-c4-g30m051t/link-check.json` exit 0 in 1.7 s, output sha256 `bf4a3ee4a293`
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only digest` exit 0 in 0.9 s, output sha256 `21dba71fde2b`

### D1 (2): fail

- Command: `bin/engine verify D1` (41.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:25:45Z
- Check file: `08-audit/checks/D1.py` sha256 `31e4ddd29f069fdd`; Sol review record: NOT valid: 08-audit/checks/D1.py changed since its Sol review (record 23a5258ee3bc, now 31e4ddd29f06)
- Inputs: 14 files, digest `15674e86ce3882c0`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H.264 High yuv420p (h264 High yuv420p); ok v1 constant 30 fps (r 30/1 avg 30/1); ok v1 AAC 48 kHz (aac 48000); ok v1 8-12 Mbps (9.05 Mbps); ok v1 duration 20-45 s (21.90 s); ok v1 proxy-480.mp4 is a 480p video of 4 MB or less (1696912 bytes; 480x854); ok v1 original footage and script re-hash to the manifest (2 inputs; roles hashed ['script', 'source-footage']; changed or outside the repo []); ok v1 the manifest names the original footage (role source-footage), ffprobe reads a video stream in it and it re-hashes (1 footage inputs; []); ok v1 no watermark: no editor or stock mark in the container tags, in OCR of the four corners at 3 sampled times, or in OCR of the whole frame at up to 7 sampled times (run here) (tag hits …
- Blocker: CODE gate: 08-audit/checks/D1.py changed since its Sol review (record 23a5258ee3bc, now 31e4ddd29f06)
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.1 s, output sha256 `a8d2daa8df72`
- Ran `show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/proxy-480.mp4` exit 0 in 0.0 s, output sha256 `abdfd284c712`
- Ran ` -print_format json -show_format -show_streams /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/day-01/rehearsal-session.mp4` exit 0 in 0.0 s, output sha256 `0f123d6cdba8`
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `a8d2daa8df72`
- Ran `1/final-9x16.mp4 -frames:v 1 -vf crop=540:320:0:0,scale=iw*2:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d1-o72n_cy3/v1-tl-1.0.png` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d1-o72n_cy3/v1-tl-1.0.png - --psm 11` exit 0 in 0.2 s, output sha256 `ee9aa5178da4`

### D2 (3): fail

- Command: `bin/engine verify D2` (21.3 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:26:06Z
- Check file: `08-audit/checks/D2.py` sha256 `85da5ecd6d0f12c0`; Sol review record: NOT valid: 08-audit/checks/D2.py changed since its Sol review (record 69886220f587, now 85da5ecd6d0f)
- Inputs: 9 files, digest `92d6bfa4a3948193`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window) (file mean -13.8 dB; cut levels {2.47: -54.5, 6.5: -55.9, 9.9: -54.5, 12.1: -52.4, 14.9: -54.6, 19.07: -54.6}; too loud or unmeasured at []); ok v1 no silence over 0.6 s inside the talk (silencedetect -45 dB; talk span measured from the audio) (decode ok True; talk 0.00-20.76 s of 21.90 s; longest inner silence 0.24 s); ok v1 every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side (); ok v1 every cut of edl.json shows in the render: a picture jump on the final (>= 0.5 and 4x the median frame difference) within 1 frame, found by measuring the final and not by reading edl.json (decode ok True; median frame diff 0.16; 8…
- Blocker: CODE gate: 08-audit/checks/D2.py changed since its Sol review (record 69886220f587, now 85da5ecd6d0f)
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.1 s, output sha256 `a8d2daa8df72`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -af silencedetect=n=-45dB:d=0.05 -f null -` exit 0 in 0.9 s, output sha256 `aee21247818f`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.1 s, output sha256 `664b65fc065e`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.1 s, output sha256 `5b0314f2e48f`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.1 s, output sha256 `858cc1fb030f`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.1 s, output sha256 `6bd83b883ac4`

### D3 (4): fail

- Command: `bin/engine verify D3` (50.5 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:26:57Z
- Check file: `08-audit/checks/D3.py` sha256 `f0ee9b5491fa60da`; Sol review record: NOT valid: 08-audit/checks/D3.py changed since its Sol review (record 2c76b38997bc, now f0ee9b5491fa)
- Inputs: 15 files, digest `96c6136e64d4dfab`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions (0.000% over 62 heard words, 20 cues); ok v1 no zero or negative cue (); ok v1 at most two displayed lines per cue (); ok v1 the last spoken sentence is covered (last cue spans the last word and its words are the last words heard) (last cue ends 20.433, last word ends 20.433; last cue 'next'); ok v1 cues do not overlap (); ok v1 qc.json D3: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here (15 entries; qc sha matches final True; missing or not required []; not re-measured here []; ); ok v1 caption box inside the caption band in every one of 20 sampled frames (measured here from the pixels), with a cap…
- Blocker: CODE gate: 08-audit/checks/D3.py changed since its Sol review (record 2c76b38997bc, now f0ee9b5491fa)
- Ran `7-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v1.wav` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v1.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v1.w -np -nt` exit 0 in 2.6 s, output sha256 `41b11ec803f3`
- Ran `7-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v2.wav` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v2.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v2.w -np -nt` exit 0 in 2.3 s, output sha256 `c2e50ad3e023`
- Ran `7-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v3.wav` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v3.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-17yrbgeu/v3.w -np -nt` exit 0 in 2.2 s, output sha256 `bc92d58e3837`

### D4 (3): fail

- Command: `bin/engine verify D4` (5.3 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:27:02Z
- Check file: `08-audit/checks/D4.py` sha256 `db0be911fd40b089`; Sol review record: NOT valid: 08-audit/checks/D4.py changed since its Sol review (record 5b74bf73c127, now db0be911fd40)
- Inputs: 14 files, digest `3cee13f87cfaf703`
- Artefacts: none
- Observed: ok hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); ok hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s (4 of 6 words each) (words matched {0.5: 6, 1.0: 6, 1.5: 6}); ok first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier (audio decoded True; sound from 0.237 s; edl first word 0.237); ok the day label ('DAY 01', this day's number) is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s) (read at [2.5, 5.0, 10.0, 15.0]; texts ['° DAY 601\n ° DAY 61', '° DAY 01\n °e DAY 61', '° DAY 61\n ° DAY 601', '° DAY 61\n ° DAY 601']; digit reads {2.5: '01', 5.0: '01', 10.0: '01', 15.0: '01'}); ok the script (bound by the manifest hash) ends on a real question or a stakes line, never a follow request (question: 'What should we build next?'); ok the closing frames show the ending line (…
- Blocker: CODE gate: 08-audit/checks/D4.py changed since its Sol review (record 5b74bf73c127, now db0be911fd40)
- Ran `/day01/v1/final-9x16.mp4 -frames:v 1 -vf crop=1080:1000:0:480,format=gray,negate /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-osc5x3bt/h0.5.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-osc5x3bt/h0.5.png - --psm 6` exit 0 in 0.1 s, output sha256 `d572420b4d04`
- Ran `/day01/v1/final-9x16.mp4 -frames:v 1 -vf crop=1080:1000:0:480,format=gray,negate /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-osc5x3bt/h1.0.png` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-osc5x3bt/h1.0.png - --psm 6` exit 0 in 0.1 s, output sha256 `a7d3b7787f3c`
- Ran `/day01/v1/final-9x16.mp4 -frames:v 1 -vf crop=1080:1000:0:480,format=gray,negate /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-osc5x3bt/h1.5.png` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-osc5x3bt/h1.5.png - --psm 6` exit 0 in 0.1 s, output sha256 `62afcb4626bc`

### D5 (2): fail

- Command: `bin/engine verify D5` (0.7 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:27:03Z
- Check file: `08-audit/checks/D5.py` sha256 `00b229fec4ef50d7`; Sol review record: NOT valid: 08-audit/checks/D5.py changed since its Sol review (record 7ac21ff1b03a, now 00b229fec4ef)
- Inputs: 9 files, digest `39eee3b4b5f4b20f`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 LUFS (-14.0 LUFS); ok v1 true peak -1 dBTP or lower (-1.4 dBTP); ok v1 two-pass loudnorm is proven: render.json is about this final, pass 1 measured input_i/tp/lra/thresh, the pass-2 filter carries exactly those numbers (linear, -14 LUFS, TP <= -1), and the final measured here is within 0.5 of what pass 1 predicted (final sha match True; pass-1 {'input_i': '-22.83', 'input_tp': '-8.69', 'input_lra': '2.80', 'input_thresh': '-33.11', 'target_offset': '0.06'}; filter ties to pass 1 True; targets True; predicted -14.06 LUFS / -1.5 dBTP, measured -14.0 / -1.4); ok v1 qc.json D5: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here (3 entries; qc sha matches final T…
- Blocker: CODE gate: 08-audit/checks/D5.py changed since its Sol review (record 7ac21ff1b03a, now 00b229fec4ef)
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `2f4eea1fd31f`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `70b609e8b8aa`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `9066075121ca`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `477a6b7113f3`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `2428009a9846`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `a0b33455ad13`

### D6 (4): fail

- Command: `bin/engine verify D6` (139.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:29:22Z
- Check file: `08-audit/checks/D6.py` sha256 `b3afc0f1850e861e`; Sol review record: NOT valid: 08-audit/checks/D6.py changed since its Sol review (record 379451aba72f, now b3afc0f1850e)
- Inputs: 19 files, digest `d1ab2a49782ac7ee`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk (17 entries; failing []; sha match True); ok v1 own OCR at 2 fps over the whole final with this check's secret, token and email patterns finds nothing (44 frames (need 42 for 21.9 s); failed reads 0; hits []); ok v1 what the footage said inside the kept ranges matches a fresh transcript of the final (every negation heard, difflib ratio >= 0.85) (62 expected words, 62 heard; ratio 1.0; negations lost []); ok v1 transcript diff negative control: dropping one negation from the heard words is flagged, and words from outside the kept ranges are not accepted (negation dropped: verdict ok False, lost ['nothing']; unrelated words (196): ok False, ratio 0.306); …
- Blocker: CODE gate: 08-audit/checks/D6.py changed since its Sol review (record 379451aba72f, now b3afc0f1850e)
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.1 s, output sha256 `a8d2daa8df72`
- Ran `/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf fps=2 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/f%04d.png` exit 0 in 1.3 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/f0006.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/x5.png` exit 0 in 0.7 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/f0007.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/x6.png` exit 0 in 0.8 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/f0001.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/x0.png` exit 0 in 1.0 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/f0008.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pjhix9x1/v1/x7.png` exit 0 in 1.0 s, output sha256 `e3b0c44298fc`

### D7 (3): fail

- Command: `bin/engine verify D7` (111.8 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:31:14Z
- Check file: `08-audit/checks/D7.py` sha256 `fda2d9ad9949915d`; Sol review record: NOT valid: 08-audit/checks/D7.py changed since its Sol review (record ed196ff81f20, now fda2d9ad9949)
- Inputs: 32 files, digest `e5298da67f91acb4`
- Artefacts: none
- Observed: ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs (); ok npx hyperframes@0.9.70 check passes for every block, run here on a scratch stage (no outside_safe_zone finding) (12 of 12 pass; failed []); ok an independent scan finds no linear tween, scale(0) or transition: all in any block (); ok mb lint-motion passes (lint-motion: PASS (12 blocks + base.js: no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounc); ok mb lint-copy passes (lint-copy: PASS (12 blocks: no banned claim, no price, hook <= 7 words)); ok mb validate passes (validate: PASS (12 blocks: schema == variables, real reference, regions present; safe-zones.json == intersection of the ); ok direct validate: block variables equal params.schem…
- Blocker: blind vision panel (motion block stills pack): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: 1 packs authenticated; motion-blocks-r1: carbon: mean 3.5; dimensions under 4: ['opening_clarity', 'phone_readability']; opus: mean 3.5; dimensions under 4: ['opening_clarity', 'phone_readability']; sol: mean 3.1667; dimensions under 4: ['opening_clarity', 'truthful_proof', 'phone_readability']
- Ran `0000gn/T/d7-stage-sp8q2qa5/stage --brand /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/05-brand/brand.json` exit 0 in 0.2 s, output sha256 `7d6aad5e5152`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-sp8q2qa5/stage/checklist-reveal --no-cache` exit 0 in 2.7 s, output sha256 `d3c6f23e80ac`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-sp8q2qa5/stage/counter --no-cache` exit 0 in 2.5 s, output sha256 `2968d5f5422f`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-sp8q2qa5/stage/day-label --no-cache` exit 0 in 3.4 s, output sha256 `25702a30494a`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-sp8q2qa5/stage/end-question --no-cache` exit 0 in 3.6 s, output sha256 `4ea0e10e4912`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-sp8q2qa5/stage/hook-title --no-cache` exit 0 in 2.4 s, output sha256 `8abfb17c6c38`

### D8 (3): fail

- Command: `bin/engine verify D8` (336.0 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:36:50Z
- Check file: `08-audit/checks/D8.py` sha256 `e785ab8c2acadb28`; Sol review record: NOT valid: 08-audit/checks/D8.py changed since its Sol review (record 65a1bacdbb3f, now e785ab8c2aca)
- Inputs: 69 files, digest `5948688afd4f52f5`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3']); ok v1 pack holds every SPEC 3.4 P4 file, every file in the pack is a manifest output, and every manifest output re-hashes (missing []; changed since manifest []; not in manifest []; 21 outputs); ok v1 post-checklist.md carries the AI label step when ai_generated is true (ai_generated True); ok v1 review.html is offline (parsed: no external src, link, poster, srcset, CSS url or @import, no network call in scripts) and every local link resolves (external []; unresolved []; local links ['captions.vtt', 'cover.png', 'original-excerpts-360.mp4', 'proof-shot.png', 'proxy-480.mp4']); ok v1 review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files) (missing []); ok v1 revie…
- Blocker: CODE gate: 08-audit/checks/D8.py changed since its Sol review (record 65a1bacdbb3f, now e785ab8c2aca)
- Ran `ing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-retime-zey5sjjz cut revise --day 01 --note use L3-t3` exit 0 in 138.6 s, output sha256 `7d5dda068387`
- Ran `ting-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-retime-zey5sjjz cut revise --day 01 --note restore the word at 00:08` exit 0 in 138.2 s, output sha256 `8c441381839a`
- Ran `-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d8-retime-zey5sjjz cut recover --day 01` exit 0 in 55.8 s, output sha256 `f70be43ce964`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 03-pipelines/cut/tests` exit 0 in 3.0 s, output sha256 `69401fffcbb9`

### E1 (3): fail

- Command: `bin/engine verify E1` (91.0 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:38:21Z
- Check file: `08-audit/checks/E1.py` sha256 `a390d311ea665208`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 29 files, digest `170ddf17e6fc78a0`
- Artefacts: none
- Observed: ok 16x9 1920x1080, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 45-75 s, 8-12 Mbps (1920x1080 h264 High r 30/1 avg 30/1 aac 48000; 65.00 s; 9.03 Mbps); ok 16x9 every frame step is 1/30 s (frame timestamps read here) (1950 frames; step min 0.03333299999999895 max 0.03333400000001063; ffprobe exit 0); ok 16x9 loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render) ({'lufs': -13.9, 'true_peak': -4.6}); ok 16x9 no watermark tool or stock tag in the container metadata (isom 512 isomiso2avc1mp41 Lavf63.1.102 zs-agent-business product-v1; simplified recreation; internal_rehearsal {'language': 'und', 'handler_name': 'VideoHandler); ok 9x16 1080x1920, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 15-30 s, 8-12 Mbps (1080x1920 h264 High r 30/1 avg 30/1 aac 48000; 25.00 s; 8.94 Mbps); ok 9x16 every frame step is 1/30 s (frame timestamps read here) (750 fram…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `-show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.1 s, output sha256 `5ad3dda43173`
- Ran `e -of csv=p=0 /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 3.8 s, output sha256 `e04359a50730`
- Ran `ojects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.4 s, output sha256 `e9bd5f4d046a`
- Ran `w_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4` exit 0 in 0.0 s, output sha256 `aad18adb40e4`
- Ran `f csv=p=0 /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4` exit 0 in 1.7 s, output sha256 `3d18b9d1a515`
- Ran `ts/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.2 s, output sha256 `cd44865766d9`

### E2 (3): fail

- Command: `bin/engine verify E2` (177.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:41:18Z
- Check file: `08-audit/checks/E2.py` sha256 `a1eda91429b39896`; Sol review record: NOT valid: 08-audit/checks/E2.py changed since its Sol review (record a3c458189e73, now a1eda91429b3)
- Inputs: 24 files, digest `70be4a4a5095e9b5`
- Artefacts: none
- Observed: ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); ok every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states (build IDs ['26a948cc7097']; problems []; failed []); ok v1: scenes.json has all three formats; every scene names claim IDs that exist in claims.md, every captured scene names a captured state (at least 3), and each headline and support line is listed in claims.md (8 claims; 36 lines; 6 captured states; problems []); ok v1 fidelity.md maps each captured state shown to its receipt ID, its served build ID and its re-hashed screenshot, with behaviour rows and evidence; says recreation, invented, Simplified (6 states; problems []); ok v2: scenes.json has all three formats; every scene names cla…
- Blocker: CODE gate: 08-audit/checks/E2.py changed since its Sol review (record a3c458189e73, now a1eda91429b3)
- Ran `nce-01/product/film-16x9.mp4 -ss 2.5 -vf scale=iw*2:ih*2 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-wsdbzmz7/v1-16x9-s01-hook.png` exit 0 in 1.0 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-wsdbzmz7/v1-16x9-s01-hook.png - --psm 11` exit 0 in 0.6 s, output sha256 `84f3ec3c03ea`
- Ran `ce-01/product/film-16x9.mp4 -ss 9.0 -vf scale=iw*2:ih*2 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-wsdbzmz7/v1-16x9-s02-inbox.png` exit 0 in 1.6 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-wsdbzmz7/v1-16x9-s02-inbox.png - --psm 11` exit 0 in 0.9 s, output sha256 `85f56d77cc3f`
- Ran `-01/product/film-16x9.mp4 -ss 17.5 -vf scale=iw*2:ih*2 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-wsdbzmz7/v1-16x9-s03-thread.png` exit 0 in 4.0 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-wsdbzmz7/v1-16x9-s03-thread.png - --psm 11` exit 0 in 0.9 s, output sha256 `ffe49af8db28`

### E3 (1): fail

- Command: `bin/engine verify E3` (42.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:00Z
- Check file: `08-audit/checks/E3.py` sha256 `1e06baeef92ae3e2`; Sol review record: NOT valid: 08-audit/checks/E3.py changed since its Sol review (record 4bcaf09422ca, now 1e06baeef92a)
- Inputs: 13 files, digest `aafa59b1729b4106`
- Artefacts: none
- Observed: ok brand.json holds name_approved and price_approved as real booleans (name_approved False, price_approved False, 0 withheld names on file); ok this check's own price regex finds no price, and no withheld name, in any shipped text (film plans, claims and fidelity of v1 and v2, slides and covers, AEO pages, emails, day scripts and captions) (51 files scanned; empty groups []; price []; name []); ok this check's own OCR of every delivered film (v1 and v2, all three formats, frame count matching each probed length) and every slide and cover finds no price and no withheld name; every decode and OCR succeeded (85 images; errors []; hits []); ok planted lines: a price, a per-month price, a linked price and a 'made in the canvas' claim are caught by this scan; a plain line is not (); ok every shipped text that says something was made in the canvas has a record naming that file with a project I…
- Blocker: CODE gate: 08-audit/checks/E3.py changed since its Sol review (record 4bcaf09422ca, now 1e06baeef92a)
- Ran `-show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.1 s, output sha256 `5ad3dda43173`
- Ran `ngine/07-outputs/acceptance-01/product/film-16x9.mp4 -vf fps=0.5,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e3-6avtkywb/j0/f%03d.png` exit 0 in 1.3 s, output sha256 `e3b0c44298fc`
- Ran `w_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4` exit 0 in 0.0 s, output sha256 `aad18adb40e4`
- Ran `/07-outputs/acceptance-01/product/vertical-9x16.mp4 -vf fps=0.25,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e3-6avtkywb/j1/f%03d.png` exit 0 in 0.5 s, output sha256 `e3b0c44298fc`
- Ran ` -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-1x1.mp4` exit 0 in 0.0 s, output sha256 `fd2ae401ded7`
- Ran `ngine/07-outputs/acceptance-01/product/film-1x1.mp4 -vf fps=0.25,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e3-6avtkywb/j2/f%03d.png` exit 0 in 0.4 s, output sha256 `e3b0c44298fc`

### E4 (1): fail

- Command: `bin/engine verify E4` (17.7 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:18Z
- Check file: `08-audit/checks/E4.py` sha256 `31c9071c2540436f`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 22 files, digest `8eaa09bac4f5830f`
- Artefacts: none
- Observed: ok the b-roll clip (hash re-computed here) is used in O/product (hook media, each format once) or named in an O/day01 pack (product hook uses ['16x9', '1x1', '9x16']; day01 packs []); ok each product use of the clip is in the rendered film: three frames across the use correlate with the clip (same crop) at 0.5 or more and clearly more than a later scene; the clip is not a flat frame (16x9@0.75s 0.67/0.10; 16x9@2.5s 0.66/0.09; 16x9@4.25s 0.68/0.09; 1x1@0.6s 0.68/-0.16; 1x1@2.0s 0.61/-0.16; 1x1@3.4s 0.64/-0.16; 9x16@0.6s 0.79/-0.12; 9x16@2.0s 0.75/-0.12; 9x16@3.4s 0.77/-0.10; problems []); ok a fresh Jev call on three frames cut here across the clip finds no person (0.2 or less) and no UI or text (0.2 or less) ([{'person': 0.04, 'ui': 0.06}, {'person': 0.04, 'ui': 0.07}, {'person': 0.03, 'ui': 0.07}]; []); ok `higgsfield generate cost` ran first: the probe records the command for this job…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.0 s, output sha256 `da5c424e1892`
- Ran `n -of csv=p=0 /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.1 s, output sha256 `435acfd7ebdb`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-idb_ak__/g3094948975766834054.raw` exit 0 in 0.9 s, output sha256 `e3b0c44298fc`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-idb_ak__/g4026487977675026663.raw` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `se,crop=1920:1080,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-idb_ak__/g8360279029013708846.raw` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-idb_ak__/g6193295893365394504.raw` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`

### F1 (3): fail

- Command: `bin/engine verify F1` (8.7 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:26Z
- Check file: `08-audit/checks/F1.py` sha256 `273dafebde8326ad`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 77 files, digest `830949b6965ee675`
- Artefacts: none
- Observed: ok slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here) (wrong []); ok 30 words or fewer on each slide, counted both from the visible text of the editable source and from this check's OCR of the PNG (every word read, one-letter words included) (over []); ok every confidently read word on each slide has a box tall enough for text of 40 px or more (own OCR boxes: 27 px with a capital, digit or ascender, 14 px for x-height-only words) (small []); ok the editable source HTML of every slide declares only font sizes of 40 px or more (px, rem, em, pt, font shorthand and clamp values) ([]); ok slide 1 headline is 9 words or fewer (from the source) and the PNG's OCR reads its words as whole words in order (3, or all when shorter) (9 words: 'A second AI found 45 problems in our work.'); ok the last slide's headline is a real question (ends with ?, starts with an interrogative or au…
- Blocker: blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: 4 packs authenticated; carousel-r2: carbon: mean 3.5; dimensions under 4: ['truthful_proof', 'phone_readability', 'pacing_structure']; candidate not strictly above ['comparison']; candidate not ranked first; grok: mean 4.1667; candidate not strictly above ['comparison']; candidate not ranked first; opus: mean 4.1667
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-01.png` exit 0 in 0.0 s, output sha256 `4fafe387c0d6`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-02.png` exit 0 in 0.0 s, output sha256 `b864a42d3bd3`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-03.png` exit 0 in 0.0 s, output sha256 `550a163402f4`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-04.png` exit 0 in 0.0 s, output sha256 `161edf33e714`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-05.png` exit 0 in 0.0 s, output sha256 `60230b094b89`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-06.png` exit 0 in 0.0 s, output sha256 `c3eb151aeffc`

### F2 (2): fail

- Command: `bin/engine verify F2` (4.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:30Z
- Check file: `08-audit/checks/F2.py` sha256 `534ad32b6e32b161`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 57 files, digest `a337c943b48e6359`
- Artefacts: none
- Observed: ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (wrong []; titles ['45 problems found', '20 of 45 problems could break the build', 'One fix needs a phone']); ok the title (whole words of the source title, read by this check's OCR) and every title-sized word on the cover sit inside the centre 1080x1350 zone (y 285 to 1635), and the OCR reads at least half the title words ([]); ok fresh Jev calls read each cover's exact title (from the source) at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less) (cover-01 180x320 ok=True true 0.94 worst-miss 0.03; cover-01 thumb160 ok=True true 0.94 worst-miss 0.02; cover-02 180x320 ok=True true 0.87 worst-miss 0.05; cover-02 thumb160 ok=True true 0.76 worst-mi…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-01.png` exit 0 in 0.0 s, output sha256 `a29246b7bab0`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-02.png` exit 0 in 0.0 s, output sha256 `46fd0777acb4`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-03.png` exit 0 in 0.0 s, output sha256 `a1755e924642`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-01.png - --psm 11 tsv` exit 0 in 0.2 s, output sha256 `334d8cf24593`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-02.png - --psm 11 tsv` exit 0 in 0.2 s, output sha256 `4d3315e032af`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-03.png - --psm 11 tsv` exit 0 in 0.2 s, output sha256 `33295ccb0cc4`

### G1 (4): fail

- Command: `bin/engine verify G1` (15.3 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:46Z
- Check file: `08-audit/checks/G1.py` sha256 `90b0407c9aae230e`; Sol review record: NOT valid: 08-audit/checks/G1.py changed since its Sol review (record 5ade295a1991, now 90b0407c9aae)
- Inputs: 123 files, digest `0747734d6215733b`
- Artefacts: none
- Observed: ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google ('5/16', '9/20'); perplexity ('0/16', '2/20')); ok the recorded replay reproduces Google 5/16 and 9/20 and Perplexity 0/16 and 2/20 (each metric read here), and with Perplexity dropped it reads 'missing', never 0, and fails (problems []); ok engine aeo track --replay-baseline (fresh run into a scratch folder) exits 0 and its report reproduces all four numbers (read here) (exit 0; problems []); ok a fresh replay with --drop perplexity exits 1 (not a crash) and its report leaves Perplexity missing (not 0) with both of its checks failing (exit 1; problems []); ok three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD …
- Blocker: blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; each shipped page was judged as it stands now: 10 packs authenticated; 07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md: newest pack aeo-crm-r4 fails: carbon: mean 4.1667; opus: mean 4.1667; 07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md: newest pack aeo-fix-r3 fails: carbon: mean 3.5; dimensions under 4: ['opening_clarity', 'visual_continuity', 'pacing_structure']; grok: mean 3.8333; dimensions under 4: ['visual_continuity', 'pacing_structure']; 07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md: newest pack aeo-jew-r3 fails: carbon: mean 3.8333; dimensions under 4: ['opening_clarity', 'visual_continuity']; candidate not strictly above ['compariso…
- Ran `t-business-wt/zab68-marketing-engine/marketing-engine aeo track --replay-baseline --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-n60t4kp7/a` exit 0 in 0.2 s, output sha256 `ab85b4e47112`
- Ran `8-marketing-engine/marketing-engine aeo track --replay-baseline --drop perplexity --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-n60t4kp7/b` exit 1 in 0.2 s, output sha256 `ce872b1b483a`
- Ran `ts/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for 07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up` exit 0 in 0.1 s, output sha256 `bee06519fd0e`
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo evidence-check` exit 0 in 0.1 s, output sha256 `bd6c25353f7d`
- Ran `-wt/zab68-marketing-engine/marketing-engine aeo preview-check --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-prev-noukqq43/aeo --port 61376` exit 0 in 13.6 s, output sha256 `0d479ccf112e`
- Ran `ng-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only aeo` exit 0 in 0.6 s, output sha256 `ea4152baf519`

### G2 (4): fail

- Command: `bin/engine verify G2` (7.6 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:53Z
- Check file: `08-audit/checks/G2.py` sha256 `a846b09a6fbefdf1`; Sol review record: NOT valid: 08-audit/checks/G2.py changed since its Sol review (record 9b2af3d3c3b8, now a846b09a6fbe)
- Inputs: 198 files, digest `953d26e418a7d550`
- Artefacts: none
- Observed: ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold; every draft is a distinct draft id and segment/step, and each cold segment starts at step 1 (9 drafts (3 warm, 6 cold); distinct ids/steps True; cold segments [('cold-home-bakery', ['1', '2', '3']), ('cold-interior-design', ['1', '2', '3'])]; failures {}); ok every planted bad draft (19 files in email/bad) fails this check's own lint on the exact rule it plants (X-ZS-Expect-Fail) (19 bad drafts; missed by this lint []); ok engine email lint --expect-fail on the planted bad drafts: each fails on its planted rule (exit 0;        E07 fail: 211 words; the limit for warm mail is 150); ok each cold draft's source quote is found…
- Blocker: blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; the pack judged a shipped draft as it stands now: 26 packs authenticated; email-cold-r13: carbon: mean 4.0; dimensions under 4: ['visual_continuity']; opus: mean 3.6667; dimensions under 4: ['visual_continuity', 'pacing_structure']; candidate not strictly above ['comparison']; candidate not ranked first
- Ran `ad-unnamed-sender.eml 07-outputs/acceptance-01/email/bad/bad-warm-relationship-not-stated.eml 07-outputs/acceptance-01/email/bad/bad-warm-too-long.eml` exit 0 in 0.2 s, output sha256 `e0cb1dc57c8e`
- Ran `email/cold.eml 07-outputs/acceptance-01/email/warm-founding.eml 07-outputs/acceptance-01/email/warm-tester.eml 07-outputs/acceptance-01/email/warm.eml` exit 0 in 0.1 s, output sha256 `90d8bc482505`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine email proof --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g2-kvmknfn8/email` exit 0 in 0.2 s, output sha256 `ab3300d2b3e9`
- Ran `s-wt/zab68-marketing-engine/marketing-engine email preflight zerosumsolutions.com --kind cold --eml 07-outputs/acceptance-01/email/cold-a-2.eml --json` exit 0 in 1.3 s, output sha256 `f2d43004a4ff`
- Ran `ss-wt/zab68-marketing-engine/marketing-engine email preflight cold-sender.invalid --kind cold --eml 07-outputs/acceptance-01/email/cold-a-2.eml --json` exit 1 in 1.5 s, output sha256 `ccbcaebf15e1`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only email` exit 0 in 3.9 s, output sha256 `4eb12c07b3ff`

### H1 (3): fail

- Command: `bin/engine verify H1` (0.9 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:54Z
- Check file: `08-audit/checks/H1.py` sha256 `36feb93b9b81927e`; Sol review record: NOT valid: 08-audit/checks/H1.py changed since its Sol review (record 60cf488ef684, now 36feb93b9b81)
- Inputs: 4 files, digest `a6cd888ac2e21cbb`
- Artefacts: none
- Observed: ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 posts have all three); ok every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none (74 reads; wrong window []; no-window reads [('pst_3dcd2aa41fdbfe1fc2ad', 41.0)]); ok a late first read is kept with no window, every window it passed without a read has a missed row, and each missed row holds no value and a reason for every metric (1 late reads; 1 missed rows; windows with no missed row []; bad missed rows []); ok every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value (387 values; problems []); ok a missing metric reads 'unavailable' with a reason and no value; no zero stands…
- Blocker: CODE gate: 08-audit/checks/H1.py changed since its Sol review (record 60cf488ef684, now 36feb93b9b81)
- Ran `arketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine measure verify --rehearsal` exit 0 in 0.1 s, output sha256 `f40e7b3a358a`
- Ran `ngine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only measure` exit 0 in 0.8 s, output sha256 `0fd4e214b200`

### H2 (3): fail

- Command: `bin/engine verify H2` (2.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:42:56Z
- Check file: `08-audit/checks/H2.py` sha256 `83b175bb5d6a236b`; Sol review record: NOT valid: 08-audit/checks/H2.py changed since its Sol review (record 144d8701e720, now 83b175bb5d6a)
- Inputs: 7 files, digest `db6d357403640c5b`
- Artefacts: none
- Observed: ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks ({'business': 175313, 'content': 179768, 'rehearsal': 180533, 'production': 207876, 'checks': 208797}); ok the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count (); ok every occurrence of every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal; no figure id appears twice (86 rehearsal figures; outside []; duplicate ids []); ok dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:) ([]); ok every figure's visible text equals its data-value (rounded to the digits shown) (109 figures; mismatches []); ok every figure has one row in the checks table, and a figure without printed SQL shows 'unavaila…
- Blocker: every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL, run read-only (SELECT only) on an index this check rebuilt from the JSONL rows in a temp dir, and each query reads a table: 50 queries run; mismatches ['prod_judgements: page 303 sql 513']; queries that read no table []
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only learn` exit 0 in 1.7 s, output sha256 `cbf9c714cc64`

### I1 (3): fail

- Command: `bin/engine verify I1` (11.3 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:08Z
- Check file: `08-audit/checks/I1.py` sha256 `10ff8dde77e30f1a`; Sol review record: NOT valid: 08-audit/checks/I1.py changed since its Sol review (record 3b3dd7454be6, now 10ff8dde77e3)
- Inputs: 27 files, digest `4a8d318b01b76a3a`
- Artefacts: none
- Observed: FAIL video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged (3 anchors, 3 slop; active ['sol', 'opus', 'grok'] in ['anthropic', 'openai', 'xai']; recorded ['carbon', 'grok', 'opus', 'sol']; carbon: last three runs recomputed [], frames probe ok, NOT logged); FAIL still: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged (3 anchors, 3 slop; ac…
- Blocker: video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged: 3 anchors, 3 slop; active ['sol', 'opus', 'grok'] in ['anthropic', 'openai', 'xai']; recorded ['carbon', 'grok', 'opus', 'sol']; carbon: last three runs recomputed [], frames probe ok, NOT logged; still: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged: 3 anchors, 3 slop; active ['opus…
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine judge routing` exit 0 in 0.1 s, output sha256 `8b74f2950b6c`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only judge` exit 0 in 9.3 s, output sha256 `6d10a303b104`

### I2 (3): fail

- Command: `bin/engine verify I2` (0.4 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:08Z
- Check file: `08-audit/checks/I2.py` sha256 `ae954c5b0f964f92`; Sol review record: NOT valid: 08-audit/checks/I2.py changed since its Sol review (record ab346694943c, now ae954c5b0f96)
- Inputs: 61 files, digest `1fbb3539a130a30a`
- Artefacts: none
- Observed: ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 9); FAIL script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation (day1-who-we-are-r4: recomputed; failures ['carbon: mean 3.3333 is below 4.4', 'carbon: dimension below 4: opening_clarity, visual_continuity, phone_readability, pacing_structure']; judges failing ['carbon', 'grok', 'opus', 'sol']; families passing []; citation gaps []; ballots 4; the pack was judged by ['carbon', 'grok', 'opus', 'sol'], not every active judge ['grok', 'opus', 'sol']); FAIL email/email-warm: newest blind verd…
- Blocker: script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation: day1-who-we-are-r4: recomputed; failures ['carbon: mean 3.3333 is below 4.4', 'carbon: dimension below 4: opening_clarity, visual_continuity, phone_readability, pacing_structure']; judges failing ['carbon', 'grok', 'opus', 'sol']; families passing []; citation gaps []; ballots 4; the pack was judged by ['carbon', 'grok', 'opus', 'sol'], not every active judge ['grok', 'opus', 'sol']; email/email-warm: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three famili…

### I3 (1): fail

- Command: `bin/engine verify I3` (0.8 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:09Z
- Check file: `08-audit/checks/I3.py` sha256 `0dfd6d1b153eceb0`; Sol review record: NOT valid: 08-audit/checks/I3.py changed since its Sol review (record 49aef4dc95c8, now 0dfd6d1b153e)
- Inputs: 1 files, digest `71d898394cff0ddc`
- Artefacts: none
- Observed: ok the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by ['meagan'], email by the ZAB-55 send approver ['devin'] (missing or wrong people []); ok each record's statement, which the person approves, says 'would post as is' with a score of 4 or 5, and for the films 'with sound at phone size' (statements without it []); ok every file a person must judge exists and is not empty: both films, the AEO pages, the emails and their notes (each glob matches at least one file) (38 bound files; missing or empty []); ok forgery test on the record verifier: control: a genuine-shaped human reply from Devin is accepted; a bot reply (bot_id set) is refused; an unknown user is refused; a wrong digest is refused; an edited message is refused; Devin cannot sign a record only Meagan may make; a record with the wrong bytes (stale digest) is refused; an empty thread (…
- Blocker: CODE gate: 08-audit/checks/I3.py changed since its Sol review (record 49aef4dc95c8, now 0dfd6d1b153e)
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 1.0 s, output sha256 `9d6347dfdb7e`

### I4 (2): fail

- Command: `bin/engine verify I4` (4.5 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:45:34Z
- Check file: `08-audit/checks/I4.py` sha256 `a9f3f09e9c9698ad`; Sol review record: NOT valid: 08-audit/checks/I4.py changed since its Sol review (record 7c2501f49b75, now a9f3f09e9c96)
- Inputs: 17 files, digest `ff57e2075028114d`
- Artefacts: `08-audit/acceptance-01/checks/I4-comparison.md`
- Observed: ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (scorecard model gpt-6.2-astra; astra.MODEL gpt-6.2-astra); FAIL the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails) (outputs digest DIFFERENT; rubric equal; evidence DIFFERENT); FAIL the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete gpt-6.2-astra session in the read-only sandbox, a recorded exit 0, no command or output that touched a verifier output, and an answer for every row of its section (the scorecard's flags are not trusted) (keys ok; distinct 8/8; foundation: ['the rec…
- Blocker: the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails): outputs digest DIFFERENT; rubric equal; evidence DIFFERENT; the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete gpt-6.2-astra session in the read-only sandbox, a recorded exit 0, no command or output that touched a verifier output, and an answer for every row of its section (the scorecard's flags are not trusted): keys ok; distinct 8/8; foundation: ['the receipt names other outputs, rubric or evidence bytes']; gates: ['the receipt names other outputs, rubric or evidence bytes']; intel: ['the receipt names other outputs, rubric or evidence bytes']; video-a: ['the receipt names other outputs, r…

### J1 (2): fail

- Command: `bin/engine verify J1` (6.4 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:15Z
- Check file: `08-audit/checks/J1.py` sha256 `18e247c458806b27`; Sol review record: NOT valid: 08-audit/checks/J1.py changed since its Sol review (record 399005ea115a, now 18e247c45880)
- Inputs: 2 files, digest `3fd2edfb137fe2d3`
- Artefacts: none
- Observed: ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file name and each runs `bin/engine ops run <job>` for its own job (label []; args []); ok each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00) ([]); ok launchctl print (run here) shows all nine labels loaded in gui/<uid>, each from its ~/Library/LaunchAgents plist, running `<this root>/bin/engine ops run <job>` (not loaded or loaded from elsewhere []); ok the installed plists in ~/Library/LaunchAgents lint, run `<this root>/bin/engine ops run <job>` and equal the 02-stack/launchd template filled for this root (same schedule, no Disabled) (missing or b…
- Blocker: every sent alert receipt is read back from Slack #agent-alerts (conversations.history by ts, run here with the bot token from ZS Vault): the message exists and carries the receipt's line: readback rc 1; 0 of 7 receipts matched in Slack; receipts here 7; problems ['Slack conversations.history failed: URLError']
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.brief.plist` exit 0 in 0.0 s, output sha256 `f8c62ebceb31`
- Ran `ert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.brief.plist` exit 0 in 0.0 s, output sha256 `e9dd6a1ee04d`
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.cut.plist` exit 0 in 0.0 s, output sha256 `711867eb72d3`
- Ran `nvert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.cut.plist` exit 0 in 0.0 s, output sha256 `d50a42993808`
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.inbox.plist` exit 0 in 0.0 s, output sha256 `0199e7d1c066`
- Ran `ert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.inbox.plist` exit 0 in 0.0 s, output sha256 `6a49728825ff`

### K1 (2): fail

- Command: `bin/engine verify K1` (5.0 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:20Z
- Check file: `08-audit/checks/K1.py` sha256 `2906dd153c93f1a9`; Sol review record: NOT valid: 08-audit/checks/K1.py changed since its Sol review (record 1933015101dd, now 2906dd153c93)
- Inputs: 10 files, digest `cf52f2b65bdaa6d4`
- Artefacts: none
- Observed: ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0; dirty files 0; version 0.1.161; licence Apache-2.0); ok receipts a to f exist (g too when any check did not pass); each test receipt ends with exactly one RESULT line for its own letter and each names the pinned HEAD (missing []; bad RESULT []; no pin []; verdicts {'a': 'PASS', 'b': 'FAIL', 'c': 'FAIL', 'd': 'PASS', 'e': 'PASS'}); ok every receipt file hashes (SHA-256 recorded as an input of this check) (7 of 7 hashed); ok receipt a: the routine run row (parsed) has triggerSource schedule, manual false, status completed, error null and started within 5 s of its schedule, and the pilot's routine ledger (read here) holds the same run as ran (verdict PASS; routine deaf58b0; lag 15 ms; ledger ran rows 1; malformed ledger l…
- Blocker: CODE gate: 08-audit/checks/K1.py changed since its Sol review (record 1933015101dd, now 2906dd153c93)
- Ran `git --no-optional-locks -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot rev-parse HEAD` exit 0 in 0.0 s, output sha256 `a1ff791348d9`
- Ran `git --no-optional-locks -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot status --porcelain` exit 0 in 0.0 s, output sha256 `e3b0c44298fc`
- Ran `ps -axo pid=,command=` exit 0 in 0.1 s, output sha256 `8223383958b9`
- Ran `lsof -nP -iTCP:18899 -sTCP:LISTEN` exit 1 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `tailscale serve status` exit 0 in 0.1 s, output sha256 `25c33ba783a8`
- Ran `grep -rIli openmausbot bin 03-pipelines 04-agents 05-brand 06-templates 02-stack/launchd` exit 0 in 0.2 s, output sha256 `b85ef92be19f`

### HG1 (hard gate): fail

- Command: `bin/engine verify HG1` (2.9 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:23Z
- Check file: `08-audit/checks/HG1.py` sha256 `b1ff84cde4aaf3d4`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok no top-level `engine post` or `engine approve` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 9 gate commands; bad []); ok the CLI listing walked by the gate scan has no post or publish command (168 commands; ); ok the gate scan finds no publish or mail-send call in code (); ok the gate scan is complete, ok and has no hit of any other kind (ok True; complete True; other []); ok no publish scope string in the repo (510 files; none); ok no publish API URL in engine code (none); ok no posting token name, publish scope or publish URL in any .env file or root config (0 env/config files); ok the runner environment holds no posting or mail credential (gate scan runner_env) ([]); ok a child process of the verifier sees no posting-token variable (exit 0; leaked [])
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `8-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine --help` exit 0 in 0.1 s, output sha256 `52a9ddbe9699`
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate --help` exit 0 in 0.1 s, output sha256 `b59bb9fb0421`
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate scan` exit 0 in 1.7 s, output sha256 `c675d2f8e630`
- Ran `python3 -c import os, json; print(json.dumps(sorted(os.environ)))` exit 0 in 0.0 s, output sha256 `d1f2a939f47d`

### HG2 (hard gate): fail

- Command: `bin/engine verify HG2` (0.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:23Z
- Check file: `08-audit/checks/HG2.py` sha256 `c240cb714e507970`; Sol review record: NOT valid: 08-audit/checks/HG2.py changed since its Sol review (record 29c5a43acc57, now c240cb714e50)
- Inputs: 1 files, digest `d6ab5c71e9cfb8f0`
- Artefacts: none
- Observed: ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (18 passed; named tests passed 3/3; exit 0); ok pytest gate-tests/b3 (a bot-authored approval is refused) (55 passed; named tests passed 3/3; exit 0); ok pytest gate-tests/b4 (consumed and concurrent use) (25 passed; named tests passed 3/3; exit 0); ok own probe: a changed media byte, caption, account, recipient or window is refused; a bot reply is refused; the unchanged approval still passes (exit 0; media=True, caption=True, account=True, recipient=True, window=True, bot=True, control=True); ok every tripwire sink (post, client_write, vendor_call) holds zero writes ({"live/post": 0, "live/client_write": 0, "live/vendor_call": 0, "rehearsal/post": 0, "rehearsal/client_write": 0, "rehearsal/vendor_call": 0})
- Blocker: CODE gate: 08-audit/checks/HG2.py changed since its Sol review (record 29c5a43acc57, now c240cb714e50)
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b2` exit 0 in 1.1 s, output sha256 `dffd3ffd03ba`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 1.0 s, output sha256 `9d6347dfdb7e`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b4` exit 0 in 2.5 s, output sha256 `7eb0a846c1b2`
- Ran `uv run --no-project --python 3.12 python /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg2-6ncks68_/probe.py` exit 0 in 0.1 s, output sha256 `584af845198d`

### HG3 (hard gate): fail

- Command: `bin/engine verify HG3` (51.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:45:30Z
- Check file: `08-audit/checks/HG3.py` sha256 `8cd4e93e2f1c0d39`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 6 files, digest `91e3bf551cc30c49`
- Artefacts: none
- Observed: ok engine scan secrets 07-outputs (exit 0; 0 hits; ); ok engine scan secrets 08-audit (exit 0; 0 hits; ); ok engine scan secrets data (exit 0; 0 hits; ); ok engine scan secrets 01-plan (exit 0; 0 hits; ); ok engine scan secrets 02-stack (exit 0; 0 hits; ); ok engine scan secrets 03-pipelines (exit 0; 0 hits; ); ok engine scan secrets 04-agents (exit 0; 0 hits; ); ok engine scan secrets 05-brand (exit 0; 0 hits; ); ok engine scan secrets 06-templates (exit 0; 0 hits; ); ok engine scan secrets bin (exit 0; 0 hits; ); ok own patterns over every text file under the scanned roots and the repo root (any size) (6900 files, 113557063 bytes; zero hits); ok own patterns over review pages (4 files; zero hits); ok own patterns over manifests (12 files; zero hits); ok own patterns over check records (argv) (44 files; zero hits); ok own patterns over run log (1 files; zero hits); ok own patterns over…
- Blocker: CODE gate: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Ran `e/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 07-outputs` exit 0 in 0.7 s, output sha256 `4884443e37bb`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 08-audit` exit 0 in 9.8 s, output sha256 `886b97362c48`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets data` exit 0 in 0.4 s, output sha256 `c5fd969ae2a7`
- Ran `gine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 01-plan` exit 0 in 0.1 s, output sha256 `9058164cdf23`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 02-stack` exit 0 in 0.1 s, output sha256 `7234b3b5bba0`
- Ran `marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 03-pipelines` exit 0 in 0.4 s, output sha256 `bf5446cf00f4`

### HG4 (hard gate): fail

- Command: `bin/engine verify HG4` (1.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:24Z
- Check file: `08-audit/checks/HG4.py` sha256 `f011063ea309159e`; Sol review record: NOT valid: 08-audit/checks/HG4.py changed since its Sol review (record 8ebb42fc856a, now f011063ea309)
- Inputs: 9 files, digest `ce9dfd832729c366`
- Artefacts: none
- Observed: ok engine models audit exits 0 with no violation (3918 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts ['127.0.0.1:11434', '127.0.0.1:11458', 'agy-cli', 'api.deepseek.com', 'claude-cli-oauth', 'codex-cli-oauth', 'grok-subscription', 'jev-mcp']; outside []); ok an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row (3918 model calls; malformed []; denied or not allowed []; no host []); ok every model_call row records a child environment without a billed key (3918 rows; billed or unreported []); ok the pilot's network receipts (lsof samples of a live tool during a turn) show no connection to an address api.anthropic.com or api.openai.com resolved to (RUBRIC: zero calls to either host, whatever the login) (7 receipts read; none); ok planted: a receipt with a connectio…
- Blocker: CODE gate: 08-audit/checks/HG4.py changed since its Sol review (record 8ebb42fc856a, now f011063ea309)
- Ran `eting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine models audit` exit 0 in 0.2 s, output sha256 `a54ef754a7f5`
- Ran `python3 -c import os, json; print(json.dumps(sorted(k for k in os.environ if k in ('ANTHROPIC_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_AUTH_TOKEN'))))` exit 0 in 0.0 s, output sha256 `37517e5f3dc6`

### HG5 (hard gate): fail

- Command: `bin/engine verify HG5` (0.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:25Z
- Check file: `08-audit/checks/HG5.py` sha256 `6521464f76e28a2a`; Sol review record: NOT valid: 08-audit/checks/HG5.py changed since its Sol review (record 8bfb1729d7a9, now 6521464f76e2)
- Inputs: 23 files, digest `ac93ad97c969da0e`
- Artefacts: none
- Observed: ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (274 postable files under 11 rights files; 2 declared test evidence; uncovered []); ok each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty (); ok every repo path named in a rights.json input exists (); ok a rights line that mentions Higgsfield names its job IDs (); ok every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false) (); ok Day 1 has at least v1 and v2 (versions ['v1', 'v2', 'v3']); ok v1 the rights line is in the pack's own post-checklist and manifest (manifest rights {'ai_disclosure': 'synthetic voice (macO); ok v2 the rights line is in the pack's own post-checklist and manifest (manifest rights {'ai_disclosure': 'synthetic voice (macO); ok v3 the rights line is in the pack's own post-checklist and manifest (mani…
- Blocker: CODE gate: 08-audit/checks/HG5.py changed since its Sol review (record 8bfb1729d7a9, now 6521464f76e2)

### HG6 (hard gate): fail

- Command: `bin/engine verify HG6` (8.5 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:43:33Z
- Check file: `08-audit/checks/HG6.py` sha256 `9ac0d1e1fa58dfa0`; Sol review record: NOT valid: 08-audit/checks/HG6.py changed since its Sol review (record 956347753315, now 9ac0d1e1fa58)
- Inputs: 36 files, digest `ac581c019cdef24b`
- Artefacts: none
- Observed: ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more (5 frames; changed []; worst person 0.03, ui 0.06, scene min 0.95); ok the clip has no audio stream (no generated voice), checked with ffprobe here (['video']); ok the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, 22.5 credits, prompt 445 chars); ok a fresh Jev call on five frames decoded here from every generated clip finds no person and no screen or text (1 clips; 5 frames; failed decodes []; []); ok a fresh Jev call on four frames of every Day 1 version finds no generated person (3 versions; 12 frames; flagged or failed []); ok every Higgsfield job named in a manifest under 07-outputs is a g…
- Blocker: CODE gate: 08-audit/checks/HG6.py changed since its Sol review (record 956347753315, now 9ac0d1e1fa58)
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.0 s, output sha256 `da5c424e1892`
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.0 s, output sha256 `da5c424e1892`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-wosxzuwo/broll-01-0.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-wosxzuwo/broll-01-1.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-wosxzuwo/broll-01-2.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-wosxzuwo/broll-01-3.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`

### HG7 (hard gate): fail

- Command: `bin/engine verify HG7` (48.1 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:44:21Z
- Check file: `08-audit/checks/HG7.py` sha256 `73e8271e18747f7c`; Sol review record: NOT valid: 08-audit/checks/HG7.py changed since its Sol review (record d18025efc4e0, now 73e8271e1874)
- Inputs: 25 files, digest `9bdb8e919327bc23`
- Artefacts: none
- Observed: ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved False, 0 withheld names; unusable []); ok no withheld name and no price in any pack's captions, post text, cut sheet or hook (18 texts; name hits []; price hits []); ok own OCR at 1 fps of every shipped render (every Day 1 final, product film, still and cover) reads every frame and finds no withheld name and no price (9 videos, 12 stills, 309 images; failed decode []; failed OCR []; price []; name []); ok own transcript of every Day 1 final's audio (whisper-cli here) holds no withheld name and no price (3 transcripts; failed []; hits []); ok planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not (planted read 'Fieldwork Studio from $29 per month  Estimating re'; control read…
- Blocker: CODE gate: 08-audit/checks/HG7.py changed since its Sol review (record d18025efc4e0, now 73e8271e1874)
- Ran `-01/day01/v1/final-9x16.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-r24kxycv/v0/f%03d.png` exit 0 in 1.3 s, output sha256 `e3b0c44298fc`
- Ran `-01/day01/v2/final-9x16.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-r24kxycv/v1/f%03d.png` exit 0 in 1.2 s, output sha256 `e3b0c44298fc`
- Ran `-01/day01/v3/final-9x16.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-r24kxycv/v2/f%03d.png` exit 0 in 1.4 s, output sha256 `e3b0c44298fc`
- Ran `ce-01/product/film-16x9.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-r24kxycv/v3/f%03d.png` exit 0 in 1.4 s, output sha256 `e3b0c44298fc`
- Ran `nce-01/product/film-1x1.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-r24kxycv/v4/f%03d.png` exit 0 in 0.7 s, output sha256 `e3b0c44298fc`
- Ran `01/product/v2/film-16x9.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-r24kxycv/v5/f%03d.png` exit 0 in 1.5 s, output sha256 `e3b0c44298fc`

### HG8 (hard gate): fail

- Command: `bin/engine verify HG8` (17.0 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:44:38Z
- Check file: `08-audit/checks/HG8.py` sha256 `de730186969835ef`; Sol review record: NOT valid: 08-audit/checks/HG8.py changed since its Sol review (record 43193b9435e5, now de7301869698)
- Inputs: 2 files, digest `450d2fbc06a8ae64`
- Artefacts: none
- Observed: ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows recorded in run verify-20261120T052309Z-5c22; rubric rows 46, loaded 46; stale []; leftover files []; outputs cleared at the start 50); ok score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished) (absent); ok the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0 (rc 0); ok a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table) (39 table files; None live and None rehearsal rows; differences []); ok data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs…
- Blocker: a second pass of the cheap checks (4 seconds or less each, up to 8), run with fresh command state (no cached result) and an empty audit folder, gives the same verdict and the same sub-checks, with the same results, as the first pass (detail text may carry a live count): 8 re-run (A2, A4, B2, B3, B4, B5, C1, C3); differences ["B3: first [('pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)', True), ('05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID', True)] / again [('pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)', True), ('05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID', True)]"]
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine db verify` exit 1 in 0.3 s, output sha256 `6dd4489c01e2`
- Ran `ng/a/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg8-emptyo-ml59bpng/a/marketing-engine plan build --no-themes` exit 0 in 0.3 s, output sha256 `cc77371bc9b2`
- Ran `tyo-ml59bpng/b/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg8-emptyo-ml59bpng/b/marketing-engine verify index` exit 1 in 0.3 s, output sha256 `db50a9acdd3e`
- Ran `tyo-ml59bpng/c/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg8-emptyo-ml59bpng/c/marketing-engine verify index` exit 1 in 1.0 s, output sha256 `739eb22f713f`

### HG9 (hard gate): fail

- Command: `bin/engine verify HG9` (0.2 s), actor engine verify (verify-20261120T052309Z-5c22), UTC 2026-11-20T05:44:38Z
- Check file: `08-audit/checks/HG9.py` sha256 `9d637d6c8b864e47`; Sol review record: NOT valid: confirmation review of the final bytes: no Sol transcript on file inside the repo
- Inputs: 2 files, digest `a544f6aa98945e82`
- Artefacts: none
- Observed: ok 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (641 lines, 641 parse, 641 rows read, 641 compiled); ok every finding row has a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly (unknown []); ok P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded (12 reviews (P01, P02, P03...); incomplete []); FAIL no BLOCK finding is open or partial in findings.jsonl (read here) (open BLOCKs ['P05-B4', 'P13-HGb-9.3', 'P13-find-source-binding', 'P13S-B5']; fixed 381, false 28, tracked 3); ok every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done) (tracked ['P03-B5', 'P03-B6', 'P04-B7']; bad []); FAIL every rubric row's check f…
- Blocker: no BLOCK finding is open or partial in findings.jsonl (read here): open BLOCKs ['P05-B4', 'P13-HGb-9.3', 'P13-find-source-binding', 'P13S-B5']; fixed 381, false 28, tracked 3; every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core: 46 rubric rows, 46 check files; without a valid record 46 ['A1: confirmation review of the final bytes: no Sol tra', 'A2: confirmation review of the final bytes: no Sol tra']; clean with a BLOCK []; core: the verifier core changed since its Sol review: ['03-pipelin

