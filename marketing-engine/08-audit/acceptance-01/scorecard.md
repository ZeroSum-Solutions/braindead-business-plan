# Scorecard: verify-20261119T204242Z-ad9d

Run finished 2026-11-19T20:51:25Z UTC on `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine`. Rubric SHA-256 `6e9f46e354df1ae4`.

**0 of 100** (pass mark 98). Hard gates green: 0 of 9. Open BLOCK findings: 34. Result: **NOT PASSED**.

Failed rows: A1, A2, A3, A4, B1, B2, B3, B4, B5, C1, C2, C3, C4, D1, D2, D3, D4, D5, D6, D7, D8, E1, E2, E3, E4, F1, F2, G1, G2, H1, H2, I1, I2, I3, I4, J1, K1.

Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.

| ID | Pts | Got | Status | Judge | Observed | Blocker |
|---|---|---|---|---|---|---|
| A1 | 2 | 0 | fail | CMD | ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (docto… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| A2 | 3 | 0 | fail | CMD | ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok ev… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| A3 | 3 | 0 | fail | CMD | ok every run folder under O has manifest.json (11 run folders, 11 manifests; none in []); ok every manifest has the required fields, typed and filled, and its digest mat… | re-hashing all 335 listed files matches: 07-outputs/acceptance-01/intel/manifest.json: inputs/watchlist.json hash differs; 07-outputs/acceptance-01/learning/manifest.jso… |
| A4 | 2 | 0 | fail | FILE | ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-outputs/calendar', … | every video and audio file in assets/generated and assets/audio, and every still, is indexed: 2 not indexed: ['assets/generated/p05-daily-v1/footage/clip.mp4', 'assets/g… |
| B1 | 3 | 0 | fail | CMD | FAIL gate scan: no publish scope, call, post command or approve-write command (exit 1; 4 hits: engine digest post; 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp… | gate scan: no publish scope, call, post command or approve-write command: exit 1; 4 hits: engine digest post; 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-… |
| B2 | 4 | 0 | fail | CMD | ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| B3 | 3 | 0 | fail | CMD plus HUMAN (one genuine… | ok pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result) (55 passed; exit 0); ok 05-brand/people.json loads (no ID shared… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| B4 | 2 | 0 | fail | CMD | ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; exit 0); ok the approval life is 72 hours: people.json policy, t… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| B5 | 2 | 0 | fail | CMD | ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 7 rows, intact; CLI chain_ok True, rows 7, … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| C1 | 3 | 0 | fail | CMD | FAIL at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (59 distinct outlier uploads, 81 min… | at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords: 59 distinct outlier uploads, 81 mined ho… |
| C2 | 4 | 0 | fail | CMD plus PANEL | ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '… | blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: day1-who-we-are: recorded passed Fa… |
| C3 | 2 | 0 | fail | CMD | ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| C4 | 3 | 0 | fail | CMD plus PANEL | FAIL digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the … | digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file)… |
| D1 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| D2 | 3 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every cut point is 30 dB or mo… | CODE gate: BLOCK findings against this file are still open: ['P13-D2-3'] |
| D3 | 4 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 re-transcribing the render her… | CODE gate: BLOCK findings against this file are still open: ['P13-D3-3'] |
| D4 | 3 | 0 | fail | CMD plus Jev | ok hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); ok hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s (4 of 6 words each) (words … | a fresh Jev call here on frame 0 sees a face or the real object (p 0.5 or more): Jev gave no answer |
| D5 | 2 | 0 | fail | CMD | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| D6 | 4 | 0 | fail | CMD plus Jev plus HUMAN (th… | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every qc.json D6 entry passes … | every script line traces to an event in the day log (line evidence_ref is an id in data/events.jsonl; script bound by the manifest): 7 lines; untraced ['L1', 'L2', 'L3',… |
| D7 | 3 | 0 | fail | CMD plus PANEL (stills pack) | ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_to… | the Day 1 pack records the blocks it used, at least six distinct installed blocks (a record in the pack, not a plan example): recorded per version {'v1': [], 'v2': [], '… |
| D8 | 3 | 0 | fail | CMD plus HUMAN (timed test) | ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3… | CODE gate: BLOCK findings against this file are still open: ['P13-D8-7'] |
| E1 | 3 | 0 | fail | CMD | ok 16x9 1920x1080, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 45-75 s, 8-12 Mbps (1920x1080 h264 High r 30/1 avg 30/1 aac 48000; 65.00 s; 9.03 Mbps); ok 16x9 every… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| E2 | 3 | 0 | fail | CMD plus Jev plus HUMAN (cl… | ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); … | CODE gate: BLOCK findings against this file are still open: ['P13-E2-10'] |
| E3 | 1 | 0 | fail | CMD | ok brand.json holds name_approved and price_approved as real booleans (name_approved False, price_approved False, 0 withheld names on file); ok this check's own price re… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| E4 | 1 | 0 | fail | CMD plus Jev | ok the b-roll clip (hash re-computed here) is used in O/product (hook media, each format once) or named in an O/day01 pack (product hook uses ['16x9', '1x1', '9x16']; da… | CODE gate: BLOCK findings against this file are still open: ['P13-E4-29'] |
| F1 | 3 | 0 | fail | CMD plus PANEL | ok slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here) (wrong []); ok 30 words or fewer on each slide, counted both from the visible text of the editable… | blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/acc… |
| F2 | 2 | 0 | fail | CMD plus Jev | ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (w… | fresh Jev calls on this check's own 180x320 downscale identify each cover's event (true event 0.6 or more, every other event option 0.4 or less): cover-01 ok=True true 0… |
| G1 | 4 | 0 | fail | CMD plus PANEL plus HUMAN (… | ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google ('5/16', '9/20'); … | blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/accepta… |
| G2 | 4 | 0 | fail | CMD plus PANEL | ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-o… | blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/accep… |
| H1 | 3 | 0 | fail | CMD | ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 posts have all three); ok every read's window is t… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| H2 | 3 | 0 | fail | CMD plus HUMAN (Monday revi… | ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks ({'business': 175313, 'content': 17… | every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL, run read-only (SELECT only) on an index this check rebuilt fr… |
| I1 | 3 | 0 | fail | CMD | ok video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean a… | aeo: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and an… |
| I2 | 3 | 0 | fail | PANEL | ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 9); FAIL script/day1-wh… | script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all … |
| I3 | 1 | 0 | fail | HUMAN | ok the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by ['meagan'], email by the ZAB-55 send approver ['devin'] (missing or w… | CODE gate: BLOCK findings against this file are still open: ['P13-I3-score-and-coverage'] |
| I4 | 2 | 0 | fail | ASTRA | ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (… | Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row: code 0, Astra 25, gap 25, 45 rows; no code record for []; 0… |
| J1 | 2 | 0 | fail | CMD | ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file na… | every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here; every flag a whole option of that command,… |
| K1 | 2 | 0 | fail | CMD plus ASTRA | ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0… | receipt b: the approval card reached a phone over a private route (PASS with the private route, no Funnel, an unpaired 403 and the card's Allow), or the failure is recor… |
| HG1 | gate | red | fail | CMD (grep, scope scan, CLI … | ok no top-level `engine post` or `engine approve` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 9 gate commands; bad []); FAIL… | the CLI listing walked by the gate scan has no post or publish command: 163 commands; engine digest post; the gate scan finds no publish or mail-send call in code: 02-st… |
| HG2 | gate | red | fail | CMD (negative tests against… | ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (named tests passed: 3) (18 passed; exit 0); ok pytest gate-tests/b3 (a … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| HG3 | gate | red | fail | CMD (secret scan) plus Jev … | ok engine scan secrets 07-outputs (exit 0; 0 hits; ); ok engine scan secrets 08-audit (exit 0; 0 hits; ); ok engine scan secrets data (exit 0; 0 hits; ); ok engine scan … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| HG4 | gate | red | fail | CMD (host log audit) | ok engine models audit exits 0 with no violation (2005 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts [… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| HG5 | gate | red | fail | CMD | ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (237 postable files under 10 rights files; 2 declared test evidence; uncov… | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| HG6 | gate | red | fail | CMD plus Jev on frames | ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less… | CODE gate: BLOCK findings against this file are still open: ['P13-HGb-6.6'] |
| HG7 | gate | red | fail | CMD (OCR plus transcript sc… | ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved … | CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc'] |
| HG8 | gate | red | fail | CMD | ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows… | CODE gate: BLOCK findings against this file are still open: ['P13-HGb-8.1'] |
| HG9 | gate | red | fail | CMD plus HUMAN | ok 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (598 lines, 598 parse, 598 rows rea… | no BLOCK finding is open or partial in findings.jsonl (read here): open BLOCKs ['P05-B4', 'P11R-B1', 'P11R-B2', 'P11R-B3', 'P13-D2-3', 'P13-D3-3', 'P13-D6-5', 'P13-D7-3'… |

## Row detail

### A1 (2): fail

- Command: `bin/engine verify A1` (16.6 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:42:59Z
- Check file: `08-audit/checks/A1.py` sha256 `786311111d9efd8f`; Sol review record: valid
- Inputs: 3 files, digest `f78a35d5d151f8a1`
- Artefacts: `02-stack/versions.lock.json`
- Observed: ok doctor exit 0 (exit 0); ok doctor ok flag (failed: []); ok hyperframes pin is 0.9.70 (lock says 0.9.70 (exact)); ok doctor: hyperframes installed meets the pin (doctor says 0.9.70, pin 0.9.70 (exact)); ok hyperframes version read here meets the pin (read 0.9.70, doctor 0.9.70, pin 0.9.70 (exact)); ok ffmpeg pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffmpeg installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffmpeg version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok ffprobe pin is 9.0.2 (lock says 9.0.2 (exact)); ok doctor: ffprobe installed meets the pin (doctor says 9.0.2, pin 9.0.2 (exact)); ok ffprobe version read here meets the pin (read 9.0.2, doctor 9.0.2, pin 9.0.2 (exact)); ok whisper-cli pin is 1.9.5_2 (lock says 1.9.5_2 (exact)); ok doctor: whisper-cli installed meets the pin (doctor says 1.9.5_2, pin 1.9.5_2 (exact)); ok…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine doctor --json` exit 0 in 10.5 s, output sha256 `7128239521ee`
- Ran `npx --yes hyperframes@0.9.70 --version` exit 0 in 0.5 s, output sha256 `1d46ee6d5897`
- Ran `ffmpeg -version` exit 0 in 0.0 s, output sha256 `47c46eab3fa1`
- Ran `ffprobe -version` exit 0 in 0.0 s, output sha256 `a6a9ae98aff3`
- Ran `higgsfield --version` exit 0 in 0.0 s, output sha256 `06edd8a64abf`
- Ran `claude --version` exit 0 in 0.0 s, output sha256 `45ab6b1662de`

### A2 (3): fail

- Command: `bin/engine verify A2` (0.6 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:00Z
- Check file: `08-audit/checks/A2.py` sha256 `05920ba09a941932`; Sol review record: valid
- Inputs: 1 files, digest `bbc5313df7a52a41`
- Artefacts: none
- Observed: ok SPEC 3.5 names the table list (24 or more) (24 named); ok every SPEC table has a schema (missing []); ok every table has a JSONL file in data/ (no file for []); ok every SPEC table's schema refuses an empty row (accepts {}: []); ok every live and rehearsal JSONL line parses and validates (read here) (clean); ok rehearsal rows exist in data/_rehearsal (1080 rehearsal rows); ok engine db rebuild recreates engine.sqlite with equal live and rehearsal counts (24 tables, 4375 live and 1080 rehearsal rows); ok engine db scan: no torn or invalid line in the live tables (}); ok 4 concurrent writers: every row landed once (100 rows, 100 of 100 distinct, exits [0, 0, 0, 0]); ok 4 concurrent writers: no torn or invalid row on disk (bad [], torn tail False); ok 3 concurrent writers with shared keys: each key lands once (10 shared-key rows, 110 rows, exits [0, 0, 0]); ok a repeated idempotency key…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a2-rebuild-_jbbemdu db rebuild` exit 0 in 0.2 s, output sha256 `22bf1c8da358`
- Ran `-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine db scan` exit 0 in 0.1 s, output sha256 `511df2378519`

### A3 (3): fail

- Command: `bin/engine verify A3` (1.8 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:02Z
- Check file: `08-audit/checks/A3.py` sha256 `07ae130b8c8e7ccb`; Sol review record: valid
- Inputs: 331 files, digest `2e6324e632987b00`
- Artefacts: `07-outputs/acceptance-01/manifest.json`, `07-outputs/acceptance-01/review.html`
- Observed: ok every run folder under O has manifest.json (11 run folders, 11 manifests; none in []); ok every manifest has the required fields, typed and filled, and its digest matches (11 manifests); FAIL re-hashing all 335 listed files matches (07-outputs/acceptance-01/intel/manifest.json: inputs/watchlist.json hash differs; 07-outputs/acceptance-01/learning/manifest.json: spotcheck.json hash differs); FAIL engine manifest verify on all 11 manifests (07-outputs/acceptance-01/intel/manifest.json: inputs/watchlist.json sha256 mismatch; 07-outputs/acceptance-01/learning/manifest.json: spotcheck.json sha256 mismatch); ok a file edited after the run fails the manifest and is named (unchanged copy exit 0; edited exit 1, 1 problem(s), names caption-tiktok.txt: True); ok O/manifest.json and review.html: every link resolves by relative path and SHA-256 (493 of 493 links, bad [])
- Blocker: re-hashing all 335 listed files matches: 07-outputs/acceptance-01/intel/manifest.json: inputs/watchlist.json hash differs; 07-outputs/acceptance-01/learning/manifest.json: spotcheck.json hash differs; engine manifest verify on all 11 manifests: 07-outputs/acceptance-01/intel/manifest.json: inputs/watchlist.json sha256 mismatch; 07-outputs/acceptance-01/learning/manifest.json: spotcheck.json sha256 mismatch
- Ran `e manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/manifest.json` exit 0 in 0.1 s, output sha256 `3bda17853b04`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/manifest.json` exit 0 in 0.1 s, output sha256 `1b7b7a695cbf`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/manifest.json` exit 0 in 0.1 s, output sha256 `1b7b7a695cbf`
- Ran `ifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/manifest.json` exit 0 in 0.1 s, output sha256 `1b7b7a695cbf`
- Ran `manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/email/manifest.json` exit 0 in 0.1 s, output sha256 `5786626597d8`
- Ran `manifest verify /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/manifest.json` exit 1 in 0.1 s, output sha256 `4c5d3daf1d7f`

### A4 (2): fail

- Command: `bin/engine verify A4` (0.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:02Z
- Check file: `08-audit/checks/A4.py` sha256 `1266fb188c1e6c75`; Sol review record: valid
- Inputs: 12 files, digest `bd13d86e44c2064d`
- Artefacts: none
- Observed: ok the SPEC 9 folder map exists (parsed from SPEC 9) (65 paths, missing []; runtime-only, not required: ['07-outputs/daily', '07-outputs/digest', '07-outputs/calendar', '07-outputs/dashboard', 'data/inbox.txt']); ok assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256 (4 entries); ok every indexed asset file is present and re-hashes to its SHA-256 (4 re-hashed); FAIL every video and audio file in assets/generated and assets/audio, and every still, is indexed (2 not indexed: ['assets/generated/p05-daily-v1/footage/clip.mp4', 'assets/generated/p05-safe-zone-proof.mp4']); ok engine assets verify agrees: every indexed file hashes right, none missing (verified 4 of 4, missing 0); FAIL README.md indexes every asset by ID and SHA-256 (4 of 4 assets lack their ID or SHA-256 in README.md: ['ast_1c48c6995b277184b1f0', 'ast_5c64f958a3f0aaf5347f', 'ast_7501ab0efcc7ac80ed0b']); …
- Blocker: every video and audio file in assets/generated and assets/audio, and every still, is indexed: 2 not indexed: ['assets/generated/p05-daily-v1/footage/clip.mp4', 'assets/generated/p05-safe-zone-proof.mp4']; README.md indexes every asset by ID and SHA-256: 4 of 4 assets lack their ID or SHA-256 in README.md: ['ast_1c48c6995b277184b1f0', 'ast_5c64f958a3f0aaf5347f', 'ast_7501ab0efcc7ac80ed0b']
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine assets verify` exit 0 in 0.1 s, output sha256 `0d2b5afbd0a2`
- Ran `git -c init.defaultBranch=main init -q /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-zt6zu5vg` exit 0 in 0.0 s, output sha256 `e3b0c44298fc`
- Ran `git -C /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-zt6zu5vg -c core.excludesFile=/dev/null check-ignore -v --no-index data/engine.sqlite` exit 0 in 0.0 s, output sha256 `f08e619c4f88`
- Ran ` -C /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-zt6zu5vg -c core.excludesFile=/dev/null check-ignore -v --no-index assets/raw/day-01/x.mp4` exit 0 in 0.0 s, output sha256 `dd846c00a73a`
- Ran `-C /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/a4-git-zt6zu5vg -c core.excludesFile=/dev/null check-ignore -v --no-index assets/renders/x/out.mp4` exit 0 in 0.0 s, output sha256 `c711cf61d60a`
- Ran `gjs496838hrvztd_7v7l00000gn/T/a4-git-zt6zu5vg -c core.excludesFile=/dev/null check-ignore -v --no-index 04-agents/judges/script/anchors-private/a.json` exit 0 in 0.0 s, output sha256 `bdd6e30df9cb`

### B1 (3): fail

- Command: `bin/engine verify B1` (17.8 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:20Z
- Check file: `08-audit/checks/B1.py` sha256 `16617b6faedf2c47`; Sol review record: valid
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: FAIL gate scan: no publish scope, call, post command or approve-write command (exit 1; 4 hits: engine digest post; 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-pipelines/digest/cli.py:25 cmd.post; 03-pipelines/qc/checks.py:610 call.smtp); ok gate scan: the runner environment holds no mail sender, client write credential or paid fallback (names checked 22; surviving the clean env []); ok independent: no publish, mail, client-write or billed-model credential survives into a child process (28 planted names; surviving []; in the live child env []); FAIL an independent regex pass finds no publish API, scope, mail send, `engine post` or `approve write` (367 files; 03-pipelines/digest/cli.py (engine post: add_parser("post")); ok the top-level command list has no post, publish or approve command (15+ commands listed) (31 commands; bad []); FAIL no sub-command at any depth is named…
- Blocker: gate scan: no publish scope, call, post command or approve-write command: exit 1; 4 hits: engine digest post; 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-pipelines/digest/cli.py:25 cmd.post; 03-pipelines/qc/checks.py:610 call.smtp; an independent regex pass finds no publish API, scope, mail send, `engine post` or `approve write`: 367 files; 03-pipelines/digest/cli.py (engine post: add_parser("post"); no sub-command at any depth is named post, publish or tweet, nor approve ... write; every --help exits 0: 225 help pages; bad ['digest post']; help failed none; pytest 08-audit/gate-tests/b1 (every sink counts zero writes): 27 passed, 1 failed: test_scan_of_the_real_engine_is_clean; exit 1
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate scan` exit 1 in 0.4 s, output sha256 `c6d2839f95c8`
- Ran `8-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine --help` exit 0 in 0.1 s, output sha256 `52a9ddbe9699`
- Ran `rketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo --help` exit 0 in 0.1 s, output sha256 `7f391d2c67c4`
- Ran `g-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo build --help` exit 0 in 0.1 s, output sha256 `66eaa33cbb91`
- Ran `ne/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo claim-check --help` exit 0 in 0.1 s, output sha256 `5871667afb1d`
- Ran `marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo evidence-check --help` exit 0 in 0.1 s, output sha256 `8cef4606d04c`

### B2 (4): fail

- Command: `bin/engine verify B2` (0.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:20Z
- Check file: `08-audit/checks/B2.py` sha256 `acb79a13523ff485`; Sol review record: valid
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown (9e63ffc9ad36); ok changing any one of 14 bound values (media, cover, caption, crop, labels, URL, account, destination, audience, recipients, window) gives a new digest (14 of 14 differ); ok key order and file order do not change the digest (); ok the stored approval holds the full 64-hex digest and the review card shows exactly its 12-hex short (stored ['eadfe4bb1d051eee']; card shows eadfe4bb1d05); ok a v1 approval fails on v2: v2 is refused, the replaced v1 is refused, a late approve of v1 is refused (v1 allowed before v2 True; v2 allowed False (no person has approved f8de6b7076ec); v1 allowed False; late v1 approve refused); ok a duplicate valid use is refused: first handoff gives one receipt, the second is refused and writes nothing (first receipt True; second allowed False (approval apr_0ac51…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider 08-audit/gate-tests/b2` exit 0 in 0.3 s, output sha256 `2797c158349d`

### B3 (3): fail

- Command: `bin/engine verify B3` (1.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:21Z
- Check file: `08-audit/checks/B3.py` sha256 `b4b1df51f545783d`; Sol review record: valid
- Inputs: 4 files, digest `90feec808e727758`
- Artefacts: none
- Observed: ok pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result) (55 passed; exit 0); ok 05-brand/people.json loads (no ID shared with a bot) and names at least one human with a carrier user ID (humans with an ID: ['devin', 'alex', 'meagan']); ok planted bot, unknown-ID, typed-name, screenshot, edited, journal and forged-ledger approvals are refused; a human reply is recorded ({'bot': 'refused', 'unknown id': 'refused', 'typed name': 'ignored', 'screenshot': 'refused', 'edited': 'refused', 'journal carrier': 'refused'}; approve rows from them 0; human reply recorded, authorizes True; forged ledger row allowed False (the store refused the forged row: ValidationError)); ok the carrier test result is recorded (08-audit/gate-tests/carrier.json) (carriers {'plane_comment': 'closed', 'slack_thread': 'open'}, probed 2026-11-19T11:24:07Z); ok at least one…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider 08-audit/gate-tests/b3` exit 0 in 0.4 s, output sha256 `d8889a6d1a2d`

### B4 (2): fail

- Command: `bin/engine verify B4` (0.8 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:22Z
- Check file: `08-audit/checks/B4.py` sha256 `ee177fad9714692c`; Sol review record: valid
- Inputs: 2 files, digest `f5e7781b34253d3a`
- Artefacts: none
- Observed: ok pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent) (25 passed; exit 0); ok the approval life is 72 hours: people.json policy, the gate's default and the life the gate applies (people.json policy.approval_ttl_hours 72; gate default 72.0; applied 72.0); ok a recorded approval lives 72 hours: it authorizes at 71 hours and is refused once expired (recorded life 72 h; at 71 h allowed True; after expiry allowed False (approval apr_d01ef503afd517644401 expired at 2026-11-22T20:33:22Z)); ok one approval is used once: the second use is refused as consumed (first use allowed True; second allowed False (approval apr_e87948072458f50ed621 is consumed at 2026-11-19T20:43:22Z)); ok a revoked approval is refused (allowed before True; revoke recorded; allowed after False (approval apr_16ab52b47dd0477c13a2 is revoked)); ok an approval authorizes only its own dest…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider 08-audit/gate-tests/b4` exit 0 in 0.7 s, output sha256 `d423f5b3a46c`

### B5 (2): fail

- Command: `bin/engine verify B5` (1.4 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:23Z
- Check file: `08-audit/checks/B5.py` sha256 `df60f159bad59669`; Sol review record: valid
- Inputs: 1 files, digest `0371f5c797b8745e`
- Artefacts: none
- Observed: ok the live audit chain recomputed from its bytes is intact and holds rows, and engine audit verify agrees (data/audit.jsonl: 7 rows, intact; CLI chain_ok True, rows 7, cross_check []); ok the rehearsal audit chain recomputed from its bytes is intact, and engine audit verify agrees (data/_rehearsal/audit.jsonl: 0 rows, intact; CLI chain_ok True, rows 0, cross_check []); ok engine audit verify --both exits 0 and reports ok, with the head hash the recompute gives (exit 0; ok True; head 4ade5f792682 vs recompute 4ade5f792682); ok the untouched copy of data/ verifies through the CLI (exit 0) (exit 0; chain intact); ok 7 planted breaks (edits at first, middle and last row, a deleted row, a row re-hashed alone) each fail the CLI, which names the first broken row (all 7 caught at the expected row); ok every gate decision writes an audit row: one refused and one allowed decision each add a matc…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `ngine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine audit verify --both` exit 0 in 0.1 s, output sha256 `608c70720929`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-7mpodj9p audit verify` exit 0 in 0.1 s, output sha256 `c79100516cce`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-7mpodj9p audit verify` exit 1 in 0.1 s, output sha256 `3df4f1a35d5b`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-7mpodj9p audit verify` exit 1 in 0.1 s, output sha256 `cbbf197467e1`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-7mpodj9p audit verify` exit 1 in 0.1 s, output sha256 `d91863cdf5ab`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine --root /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/b5-7mpodj9p audit verify` exit 1 in 0.1 s, output sha256 `0594e2bc0298`

### C1 (3): fail

- Command: `bin/engine verify C1` (0.9 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:24Z
- Check file: `08-audit/checks/C1.py` sha256 `24db019ed6fb2c2e`; Sol review record: valid
- Inputs: 12 files, digest `83011886d12c353a`
- Artefacts: none
- Observed: FAIL at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords (59 distinct outlier uploads, 81 mined hooks with source and rights (0 without: []) (+23 of our own, not counted; stats counts both = 104), 154 signals, 80 keywords); ok every hook (file and store) is typed into one of the known hook classes, none untyped (types ['confession', 'contrarian', 'number', 'past-vs-future', 'question', 'relatable', 'reveal']); ok every observation carries an https source URL and a rights_note (404 rows; missing []); ok three or more external source types (video platform, search suggest, web feeds or HN; anchored hosts, feeds really captured) (['hacker-news', 'search-suggest', 'web-feed', 'youtube']; kinds ['hook', 'keyword', 'outlier', 'signal', 'trend']); ok no TikTok scrape and no private IG scrape: no observation or scan row …
- Blocker: at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords: 59 distinct outlier uploads, 81 mined hooks with source and rights (0 without: []) (+23 of our own, not counted; stats counts both = 104), 154 signals, 80 keywords; intel manifest.json: every listed input and output re-hashes: 5 outputs, 9 files re-hashed; inputs/watchlist.json changed since the manifest
- Ran `b68-marketing-engine/marketing-engine intel verify-planted --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/verify-c1-fnnslp2h/planted-test.json` exit 0 in 0.1 s, output sha256 `c8854078daba`
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine intel stats` exit 0 in 0.1 s, output sha256 `32d99f0cbd44`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only intel` exit 0 in 0.2 s, output sha256 `5b988027e3cb`

### C2 (4): fail

- Command: `bin/engine verify C2` (2.4 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:26Z
- Check file: `08-audit/checks/C2.py` sha256 `52780b736c4beadc`; Sol review record: valid
- Inputs: 45 files, digest `efff572821375e30`
- Artefacts: none
- Observed: ok eight scripts day-01.md to day-08.md exist (8 of 8); ok each script's date is Day 1 = 2026-11-23 through Day 8 = 2026-11-30, in order ([('2026-11-23', '2026-11-23', '1'), ('2026-11-24', '2026-11-24', '2')]); ok at least four pillars across the eight scripts, all from the allowed set (['build', 'decisions', 'human', 'story']); ok each script is tied to a real event with a source link or a human note (bad []); ok own lint of all eight: hook 7 words or fewer and 2 s or less, word range, real question or stakes ending, no begging, no result promise, ## Shots block (8 pass); ok own planted test: a 9-word hook, a begging ending, a missing shots block, a promise in the hook and an over-long ending option each fail; a clean script passes (clean []; not caught []); ok every day has real Sol and Carbon critiques (model, family, findings or claims checked) with an accepted change present in the…
- Blocker: blind text panel (script): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: day1-who-we-are: recorded passed False; recomputed from ballots: failing ["carbon: mean 1.833; dimensions under 4: ['opening_clarity', 'pacing_structure', 'phone_readability', 'truthful_proof', 'visual_continuity', 'voice']; candidate 1.833 not above every control [2.5, 1.5, 1.667, 2.0]", "grok: mean 3.000; dimensions under 4: ['pacing_structure', 'phone_readability', 'truthful_proof', 'visual_continuity']; candidate 3.000 not above every control [3.0, 1.833, 1.833, 2.0]", "opus: mean 2.833; dimensions under 4: ['pacing_structure', 'phone_readability', 'truthful_proof', 'visual_continuity', 'voice']", "sol: mean 2.167; dimensions under 4: ['opening_clarity', 'pacing_structure', 'phone_readability', 'truthful_proof', 'visual_continuity', 'voice']; candidat…
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine script lint` exit 0 in 0.1 s, output sha256 `95b6743e78a8`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine script verify-planted` exit 0 in 0.1 s, output sha256 `216b72d63d5f`
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only script` exit 0 in 2.2 s, output sha256 `f38a66201aec`

### C3 (2): fail

- Command: `bin/engine verify C3` (0.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:27Z
- Check file: `08-audit/checks/C3.py` sha256 `582e75b96f601fc9`; Sol review record: valid
- Inputs: 3 files, digest `cdd13d19f48e189e`
- Artefacts: none
- Observed: ok exactly 66 rows, one per date from 2026-11-23 to 2027-01-27, no gaps or repeats (66 rows; first 2026-11-23, last 2027-01-27); ok the rows are numbered Day 1 to Day 66 in order (days [1, 2, 3]...[65, 66]); ok every row has a pillar, a ZAB milestone with a link that opens exactly that ticket, an owner and a status (incomplete []; Plane pattern known); ok Day 1 is Monday 2026-11-23, soft launch 2027-01-14 is Day 53, public launch 2027-01-27 is Day 66 (Day 1 of 66; Day 53 of 66; Day 66 of 66); ok hours per person per week stay within 40 (Devin), 15 (Alex) and 15 (Meagan), recomputed from the rows (every row has finite hours of 0 or more) (10 weeks; over []; bad hours []); ok Days 1 to 8 carry the same script ID and pillar as week/scripts.json, and no other row names a script that is not there (8 scripts; mismatched []; stray []); ok Meagan is on camera only on Day 1 and Day 66 (rule from…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `rketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine plan check` exit 0 in 0.1 s, output sha256 `64136947f9d5`
- Ran `g-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only plan` exit 0 in 0.1 s, output sha256 `831112c677b5`

### C4 (3): fail

- Command: `bin/engine verify C4` (3.8 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:30Z
- Check file: `08-audit/checks/C4.py` sha256 `dfa1bd96240bff1d`; Sol review record: valid
- Inputs: 18 files, digest `cf84989adc97ee8a`
- Artefacts: none
- Observed: FAIL digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file) (counted [5, 5, 5, 1, 10] against [5, 5, 5, 3, 10]; wrong headings []); ok every item in every section carries a URL, and items are numbered (ranked) 1..n in order (without a URL []; misnumbered []); ok each of the 5 outliers has a hook (quoted title), a why (its own sentence) and a URL (5 outliers; missing hook or why []); ok digest.html renders five <h2> sections, links every item URL of digest.md, shows each outlier's hook and why, and loads no script, stylesheet or image from outside (5 h2 sections; 26 item URLs, not linked []; hook/why not shown []; external 0); FAIL the card is in #agent-inbox (read back from Slack at the receipt's ts, same text), the receipt names this exact digest.md, and the card's counts …
- Blocker: digest.md holds, in order, sections 1-5 titled outliers, signals, rising keywords, AEO changes and ranked ideas with 5, 5, 5, 3 and 10 items (counted here from the file): counted [5, 5, 5, 1, 10] against [5, 5, 5, 3, 10]; wrong headings []; the card is in #agent-inbox (read back from Slack at the receipt's ts, same text), the receipt names this exact digest.md, and the card's counts are the digest's: message read back, text matches; receipt digest matches file False; card counts [5, 5, 5, 3, 10] vs [5, 5, 5, 1, 10]; blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: digest-2026-W47-r4: recorded passed False; recomputed from ballots: failing ["carbon: mean 3.667; dimensions under 4: ['phone_readability', 'truthful_proof']", "grok: mean 4.000; dimensions under 4: ['truthful_proof']", "opus: mean 3.500; dime…
- Ran `iness-wt/zab68-marketing-engine/marketing-engine links check --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/verify-c4-h7njycxj/link-check.json` exit 0 in 2.9 s, output sha256 `45959544424d`
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only digest` exit 0 in 0.3 s, output sha256 `d2f4cb24d86e`

### D1 (2): fail

- Command: `bin/engine verify D1` (9.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:39Z
- Check file: `08-audit/checks/D1.py` sha256 `23a5258ee3bc9f86`; Sol review record: valid
- Inputs: 14 files, digest `c8bdda12ea297b6e`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 1080x1920 (1080x1920); ok v1 H.264 High yuv420p (h264 High yuv420p); ok v1 constant 30 fps (r 30/1 avg 30/1); ok v1 AAC 48 kHz (aac 48000); ok v1 8-12 Mbps (9.23 Mbps); ok v1 duration 20-45 s (21.90 s); ok v1 proxy-480.mp4 is a 480p video of 4 MB or less (1680538 bytes; 480x854); ok v1 original footage and script re-hash to the manifest (2 inputs; roles hashed ['script', 'source-footage']; changed or outside the repo []); ok v1 the manifest names the original footage (role source-footage), ffprobe reads a video stream in it and it re-hashes (1 footage inputs; []); ok v1 no watermark: no editor or stock mark in the container tags or in OCR of the four corners at 3 sampled times (run here) (tag hits []; corner hits []; failed reads []); ok v1 qc.json D…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `63e11c02ca65`
- Ran `show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/proxy-480.mp4` exit 0 in 0.0 s, output sha256 `c208f2531c34`
- Ran ` -print_format json -show_format -show_streams /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/day-01/rehearsal-session.mp4` exit 0 in 0.0 s, output sha256 `0f123d6cdba8`
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `63e11c02ca65`
- Ran `1/final-9x16.mp4 -frames:v 1 -vf crop=540:320:0:0,scale=iw*2:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d1-iob760rg/v1-tl-1.0.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d1-iob760rg/v1-tl-1.0.png - --psm 11` exit 0 in 0.1 s, output sha256 `2b253e7a4ffb`

### D2 (3): fail

- Command: `bin/engine verify D2` (5.4 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:45Z
- Check file: `08-audit/checks/D2.py` sha256 `69886220f587c4cb`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-D2-3']
- Inputs: 9 files, digest `bc88335906df848d`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window) (file mean -13.8 dB; cut levels {2.47: -54.5, 6.5: -55.9, 9.9: -54.5, 12.1: -52.4, 14.9: -54.6, 19.07: -54.6}; too loud or unmeasured at []); ok v1 no silence over 0.6 s inside the talk (silencedetect -45 dB; talk span measured from the audio) (decode ok True; talk 0.00-20.76 s of 21.90 s; longest inner silence 0.24 s); ok v1 every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side (); ok v1 blackdetect ran to the end and finds nothing (decode ok True; 0 hits); ok v1 freezedetect ran to the end and finds no frozen picture of 4 s or more (a change at least every 4 s) (decode ok True; 0 hits); ok v1 no repeated take: te…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-D2-3']
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `63e11c02ca65`
- Ran `-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -af silencedetect=n=-45dB:d=0.05 -f null -` exit 0 in 0.4 s, output sha256 `08b1d6026662`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.0 s, output sha256 `7b52cb9e1674`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.0 s, output sha256 `d3d419721a0d`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.0 s, output sha256 `4616c3ffb21f`
- Ran `/projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af volumedetect -f null -` exit 0 in 0.0 s, output sha256 `8e5b43b1bfea`

### D3 (4): fail

- Command: `bin/engine verify D3` (3.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:48Z
- Check file: `08-audit/checks/D3.py` sha256 `2c76b38997bce2a1`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-D3-3']
- Inputs: 12 files, digest `36ccba0c0cc00d8b`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions (0.000% over 62 heard words, 20 cues); ok v1 no zero or negative cue (); ok v1 at most two displayed lines per cue (); ok v1 the last spoken sentence is covered (last cue spans the last word and its words are the last words heard) (last cue ends 20.407, last word ends 20.407; last cue 'next'); ok v1 cues do not overlap (); ok v1 qc.json D3 entries pass and describe the final bytes on disk (15 entries; qc sha matches final True; ); ok v2 re-transcribing the render here (whisper-cli) gives WER 2% or less against the captions (0.000% over 62 heard words, 20 cues); ok v2 no zero or negative cue (); ok v2 at most two displayed lines per cue (); ok v2 the last spoken se…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-D3-3']
- Ran `7-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v1.wav` exit 0 in 0.0 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v1.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v1.w -np -nt` exit 0 in 1.2 s, output sha256 `3741a012d4ae`
- Ran `7-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v2.wav` exit 0 in 0.0 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v2.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v2.w -np -nt` exit 0 in 0.9 s, output sha256 `5fd6962a72c7`
- Ran `7-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v3.wav` exit 0 in 0.0 s, output sha256 `e3b0c44298fc`
- Ran `lders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v3.wav -l en -otxt -of /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d3-e7l86r_b/v3.w -np -nt` exit 0 in 1.0 s, output sha256 `37c30c3c25fa`

### D4 (3): fail

- Command: `bin/engine verify D4` (3.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:51Z
- Check file: `08-audit/checks/D4.py` sha256 `5b74bf73c12760ac`; Sol review record: valid
- Inputs: 14 files, digest `6568c9e100c115d1`
- Artefacts: none
- Observed: ok hook text is 7 words or fewer (6 words: 'Nothing works yet. We start anyway.'); ok hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s (4 of 6 words each) (words matched {0.5: 5, 1.0: 6, 1.5: 6}); ok first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier (audio decoded True; sound from 0.237 s; edl first word 0.237); ok the day label ('DAY 01', this day's number) is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s) (read at [5.0, 10.0, 15.0]; texts ['° DAY @O1\n ° DAY 61', '° DAY 01\n °e DAY 61', '° DAY 01\n ° DAY 601', '° DAY 01\n ° DAY 601']); ok the script (bound by the manifest hash) ends on a real question or a stakes line, never a follow request (question: 'What should we build next?'); ok the closing frames show the ending line (OCR matches 4 of 5 words) (5 of 5 words in the last 0.4 s); ok th…
- Blocker: a fresh Jev call here on frame 0 sees a face or the real object (p 0.5 or more): Jev gave no answer
- Ran `/day01/v1/final-9x16.mp4 -frames:v 1 -vf crop=1080:1000:0:480,format=gray,negate /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-scd0l3dv/h0.5.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-scd0l3dv/h0.5.png - --psm 6` exit 0 in 0.1 s, output sha256 `1f2eae3e2e59`
- Ran `/day01/v1/final-9x16.mp4 -frames:v 1 -vf crop=1080:1000:0:480,format=gray,negate /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-scd0l3dv/h1.0.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-scd0l3dv/h1.0.png - --psm 6` exit 0 in 0.1 s, output sha256 `a7d3b7787f3c`
- Ran `/day01/v1/final-9x16.mp4 -frames:v 1 -vf crop=1080:1000:0:480,format=gray,negate /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-scd0l3dv/h1.5.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d4-scd0l3dv/h1.5.png - --psm 6` exit 0 in 0.1 s, output sha256 `62afcb4626bc`

### D5 (2): fail

- Command: `bin/engine verify D5` (0.5 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:43:52Z
- Check file: `08-audit/checks/D5.py` sha256 `7ac21ff1b03a392f`; Sol review record: valid
- Inputs: 6 files, digest `18bb0631d0a0faf1`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 integrated loudness -14 +/- 1 LUFS (-14.0 LUFS); ok v1 true peak -1 dBTP or lower (-1.4 dBTP); ok v1 qc.json D5 entries pass and describe the final bytes on disk (3 entries; qc sha matches final True; ); ok v2 integrated loudness -14 +/- 1 LUFS (-14.0 LUFS); ok v2 true peak -1 dBTP or lower (-1.4 dBTP); ok v2 qc.json D5 entries pass and describe the final bytes on disk (3 entries; qc sha matches final True; ); ok v3 integrated loudness -14 +/- 1 LUFS (-14.0 LUFS); ok v3 true peak -1 dBTP or lower (-1.5 dBTP); ok v3 qc.json D5 entries pass and describe the final bytes on disk (3 entries; qc sha matches final True; )
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `2444921634d3`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `2a1ed64dd66e`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `237bd1e44451`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `37fc5c39e3b1`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `0cae87815968`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `525d47400f90`

### D6 (4): fail

- Command: `bin/engine verify D6` (19.5 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:44:11Z
- Check file: `08-audit/checks/D6.py` sha256 `379451aba72fb20e`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-D6-5']
- Inputs: 14 files, digest `671b3b04fcf25407`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured) (['v1', 'v2', 'v3']); ok v1 every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk (17 entries; failing []; sha match True); ok v1 own OCR at 2 fps over the whole final with this check's secret, token and email patterns finds nothing (44 frames (need 42 for 21.9 s); failed reads 0; hits []); ok v1 redactions.json is about these final bytes: no unmasked hit, 2 fps, every frame OCR'd (count recomputed from ffprobe), Jev scan ok (sha match True; unmasked 0, ocr 44/43 (need 42), jev_ok True, highest p 0.26); ok v2 every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk (17 entries; failing []; sha match True); ok v2 own OCR at 2 fps over the whole final with this check's secret, token and email p…
- Blocker: every script line traces to an event in the day log (line evidence_ref is an id in data/events.jsonl; script bound by the manifest): 7 lines; untraced ['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7']; 36 events
- Ran `how_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4` exit 0 in 0.0 s, output sha256 `63e11c02ca65`
- Ran `/marketing-engine/07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf fps=2 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/f%04d.png` exit 0 in 0.7 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/f0006.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/x5.png` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/f0007.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/x6.png` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/f0001.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/x0.png` exit 0 in 0.4 s, output sha256 `e3b0c44298fc`
- Ran `6838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/f0008.png -vf scale=iw*3:-1,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d6-pk6jkrzq/v1/x7.png` exit 0 in 0.4 s, output sha256 `e3b0c44298fc`

### D7 (3): fail

- Command: `bin/engine verify D7` (117.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:46:08Z
- Check file: `08-audit/checks/D7.py` sha256 `ed196ff81f20e9b2`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-D7-3', 'P13-D7-6']
- Inputs: 17 files, digest `29450e2ccf452db2`
- Artefacts: none
- Observed: ok exactly the twelve named blocks exist (12 found; missing []; extra []); ok every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs (); ok npx hyperframes@0.9.70 check passes for every block, run here on a scratch stage (no outside_safe_zone finding) (12 of 12 pass; failed []); ok an independent scan finds no linear tween, scale(0) or transition: all in any block (); ok mb lint-motion passes (lint-motion: PASS (12 blocks + base.js: no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounc); ok mb lint-copy passes (lint-copy: PASS (12 blocks: no banned claim, no price, hook <= 7 words)); ok mb validate passes (validate: PASS (12 blocks: schema == variables, real reference, regions present; safe-zones.json == intersection of the ); ok every block carries the brand.json accent colour in…
- Blocker: the Day 1 pack records the blocks it used, at least six distinct installed blocks (a record in the pack, not a plan example): recorded per version {'v1': [], 'v2': [], 'v3': []}; the pack has no plan.json or blocks.json; blind vision panel (motion block stills pack): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/acceptance-01/blind/motion: the panel has not judged this type
- Ran `0000gn/T/d7-stage-x0vkn3m9/stage --brand /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/05-brand/brand.json` exit 0 in 0.3 s, output sha256 `21ba91263886`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-x0vkn3m9/stage/checklist-reveal --no-cache` exit 0 in 2.3 s, output sha256 `7b1b452e8b23`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-x0vkn3m9/stage/counter --no-cache` exit 0 in 2.3 s, output sha256 `c7db7b6513db`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-x0vkn3m9/stage/day-label --no-cache` exit 0 in 1.9 s, output sha256 `401ea3f54bce`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-x0vkn3m9/stage/end-question --no-cache` exit 0 in 1.9 s, output sha256 `87b1aa13902b`
- Ran `npx --yes hyperframes@0.9.70 check /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/d7-stage-x0vkn3m9/stage/hook-title --no-cache` exit 0 in 2.1 s, output sha256 `dfcb204402b1`

### D8 (3): fail

- Command: `bin/engine verify D8` (2.5 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:46:11Z
- Check file: `08-audit/checks/D8.py` sha256 `65a1bacdbb3f9adb`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-D8-7']
- Inputs: 63 files, digest `20f2db0e368f6951`
- Artefacts: none
- Observed: ok Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured; the one-caption change is checked below) (['v1', 'v2', 'v3']); ok v1 pack holds every SPEC 3.4 P4 file, every file in the pack is a manifest output, and every manifest output re-hashes (missing []; changed since manifest []; not in manifest []; 19 outputs); ok v1 post-checklist.md carries the AI label step when ai_generated is true (ai_generated True); ok v1 review.html is offline (parsed: no external src, link, poster, srcset, CSS url or @import, no network call in scripts) and every local link resolves (external []; unresolved []; local links ['captions.vtt', 'cover.png', 'original-excerpts-360.mp4', 'proof-shot.png', 'proxy-480.mp4']); ok v1 review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files) (missing []); ok v1 revie…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-D8-7']
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider 03-pipelines/cut/tests` exit 0 in 2.2 s, output sha256 `f89b23f0ff51`

### E1 (3): fail

- Command: `bin/engine verify E1` (63.7 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:47:14Z
- Check file: `08-audit/checks/E1.py` sha256 `a390d311ea665208`; Sol review record: valid
- Inputs: 29 files, digest `ad82d1c841a79e4d`
- Artefacts: none
- Observed: ok 16x9 1920x1080, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 45-75 s, 8-12 Mbps (1920x1080 h264 High r 30/1 avg 30/1 aac 48000; 65.00 s; 9.03 Mbps); ok 16x9 every frame step is 1/30 s (frame timestamps read here) (1950 frames; step min 0.03333299999999895 max 0.03333400000001063; ffprobe exit 0); ok 16x9 loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render) ({'lufs': -13.9, 'true_peak': -4.6}); ok 16x9 no watermark tool or stock tag in the container metadata (isom 512 isomiso2avc1mp41 Lavf63.1.102 zs-agent-business product-v1; simplified recreation; internal_rehearsal {'language': 'und', 'handler_name': 'VideoHandler); ok 9x16 1080x1920, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, 15-30 s, 8-12 Mbps (1080x1920 h264 High r 30/1 avg 30/1 aac 48000; 25.00 s; 8.94 Mbps); ok 9x16 every frame step is 1/30 s (frame timestamps read here) (750 fram…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `-show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.1 s, output sha256 `326b97927f6f`
- Ran `e -of csv=p=0 /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 2.8 s, output sha256 `e04359a50730`
- Ran `ojects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.3 s, output sha256 `0926ecc4de5c`
- Ran `w_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4` exit 0 in 0.0 s, output sha256 `7dabbd210f63`
- Ran `f csv=p=0 /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4` exit 0 in 1.2 s, output sha256 `3d18b9d1a515`
- Ran `ts/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4 -vn -af ebur128=peak=true -f null -` exit 0 in 0.1 s, output sha256 `d05ed1636c12`

### E2 (3): fail

- Command: `bin/engine verify E2` (97.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:48:52Z
- Check file: `08-audit/checks/E2.py` sha256 `a3c458189e7319c1`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-E2-10']
- Inputs: 22 files, digest `5f4a8702114ad762`
- Artefacts: none
- Observed: ok at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here (7 states, 7 receipts; changed or missing []); ok every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states (build IDs ['26a948cc7097']; problems []; failed []); ok v1: scenes.json has all three formats; every scene names claim IDs that exist in claims.md, every captured scene names a captured state (at least 3), and each headline and support line is listed in claims.md (8 claims; 36 lines; 6 captured states; problems []); ok v1 fidelity.md maps each captured state shown to its receipt ID, its served build ID and its re-hashed screenshot, with behaviour rows and evidence; says recreation, invented, Simplified (6 states; problems []); ok v2: scenes.json has all three formats; every scene names cla…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-E2-10']
- Ran `nce-01/product/film-16x9.mp4 -ss 2.5 -vf scale=iw*2:ih*2 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-s7_lm7rn/v1-16x9-s01-hook.png` exit 0 in 0.8 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-s7_lm7rn/v1-16x9-s01-hook.png - --psm 11` exit 0 in 0.4 s, output sha256 `21e29ad3c391`
- Ran `ce-01/product/film-16x9.mp4 -ss 9.0 -vf scale=iw*2:ih*2 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-s7_lm7rn/v1-16x9-s02-inbox.png` exit 0 in 0.9 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-s7_lm7rn/v1-16x9-s02-inbox.png - --psm 11` exit 0 in 0.6 s, output sha256 `85f56d77cc3f`
- Ran `-01/product/film-16x9.mp4 -ss 17.5 -vf scale=iw*2:ih*2 -frames:v 1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-s7_lm7rn/v1-16x9-s03-thread.png` exit 0 in 1.7 s, output sha256 `e3b0c44298fc`
- Ran `/opt/homebrew/bin/tesseract /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e2-s7_lm7rn/v1-16x9-s03-thread.png - --psm 11` exit 0 in 0.7 s, output sha256 `ffe49af8db28`

### E3 (1): fail

- Command: `bin/engine verify E3` (30.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:49:22Z
- Check file: `08-audit/checks/E3.py` sha256 `4bcaf09422ca81f7`; Sol review record: valid
- Inputs: 13 files, digest `fa51a14b2a392e25`
- Artefacts: none
- Observed: ok brand.json holds name_approved and price_approved as real booleans (name_approved False, price_approved False, 0 withheld names on file); ok this check's own price regex finds no price, and no withheld name, in any shipped text (film plans, claims and fidelity of v1 and v2, slides and covers, AEO pages, emails, day scripts and captions) (51 files scanned; empty groups []; price []; name []); ok this check's own OCR of every delivered film (v1 and v2, all three formats, frame count matching each probed length) and every slide and cover finds no price and no withheld name; every decode and OCR succeeded (85 images; errors []; hits []); ok planted lines: a price, a per-month price, a linked price and a 'made in the canvas' claim are caught by this scan; a plain line is not (); ok every shipped text that says something was made in the canvas has a record naming that file with a project I…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `-show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.1 s, output sha256 `326b97927f6f`
- Ran `ngine/07-outputs/acceptance-01/product/film-16x9.mp4 -vf fps=0.5,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e3-3i42z1y1/j0/f%03d.png` exit 0 in 0.9 s, output sha256 `e3b0c44298fc`
- Ran `w_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/vertical-9x16.mp4` exit 0 in 0.0 s, output sha256 `7dabbd210f63`
- Ran `/07-outputs/acceptance-01/product/vertical-9x16.mp4 -vf fps=0.25,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e3-3i42z1y1/j1/f%03d.png` exit 0 in 0.4 s, output sha256 `e3b0c44298fc`
- Ran ` -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-1x1.mp4` exit 0 in 0.0 s, output sha256 `ca3454332bdd`
- Ran `ngine/07-outputs/acceptance-01/product/film-1x1.mp4 -vf fps=0.25,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e3-3i42z1y1/j2/f%03d.png` exit 0 in 0.3 s, output sha256 `e3b0c44298fc`

### E4 (1): fail

- Command: `bin/engine verify E4` (18.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:49:40Z
- Check file: `08-audit/checks/E4.py` sha256 `31c9071c2540436f`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-E4-29']
- Inputs: 22 files, digest `d5c107a8de3dfdd5`
- Artefacts: none
- Observed: ok the b-roll clip (hash re-computed here) is used in O/product (hook media, each format once) or named in an O/day01 pack (product hook uses ['16x9', '1x1', '9x16']; day01 packs []); ok each product use of the clip is in the rendered film: three frames across the use correlate with the clip (same crop) at 0.5 or more and clearly more than a later scene; the clip is not a flat frame (16x9@0.75s 0.66/0.10; 16x9@2.5s 0.66/0.09; 16x9@4.25s 0.67/0.09; 1x1@0.6s 0.68/-0.16; 1x1@2.0s 0.61/-0.16; 1x1@3.4s 0.64/-0.16; 9x16@0.6s 0.79/-0.12; 9x16@2.0s 0.75/-0.12; 9x16@3.4s 0.77/-0.10; problems []); ok a fresh Jev call on three frames cut here across the clip finds no person (0.2 or less) and no UI or text (0.2 or less) ([{'person': 0.03, 'ui': 0.05}, {'person': 0.03, 'ui': 0.06}, {'person': 0.04, 'ui': 0.08}]; []); ok `higgsfield generate cost` ran first: the probe records the command for this job…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-E4-29']
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.0 s, output sha256 `da5c424e1892`
- Ran `n -of csv=p=0 /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/product/film-16x9.mp4` exit 0 in 0.0 s, output sha256 `435acfd7ebdb`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-x_veg8vg/g2793678043378427381.raw` exit 0 in 0.7 s, output sha256 `e3b0c44298fc`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-x_veg8vg/g8531629076889263518.raw` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `se,crop=1920:1080,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-x_veg8vg/g7238349203452763057.raw` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ames:v 1 -vf null,scale=32:18:flags=area,format=gray -f rawvideo /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/e4-x_veg8vg/g6364821161198895677.raw` exit 0 in 0.2 s, output sha256 `e3b0c44298fc`

### F1 (3): fail

- Command: `bin/engine verify F1` (7.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:49:48Z
- Check file: `08-audit/checks/F1.py` sha256 `273dafebde8326ad`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-F1-stills-gates', 'P13-F1-panel']
- Inputs: 57 files, digest `84cc4a0bec657b89`
- Artefacts: none
- Observed: ok slide-01.png to slide-06.png exist and are 1080x1350 (ffprobe here) (wrong []); ok 30 words or fewer on each slide, counted both from the visible text of the editable source and from this check's OCR of the PNG (every word read, one-letter words included) (over []); ok every confidently read word on each slide has a box tall enough for text of 40 px or more (own OCR boxes: 27 px with a capital, digit or ascender, 14 px for x-height-only words) (small []); ok the editable source HTML of every slide declares only font sizes of 40 px or more (px, rem, em, pt, font shorthand and clamp values) ([]); ok slide 1 headline is 9 words or fewer (from the source) and the PNG's OCR reads its words as whole words in order (3, or all when shorter) (9 words: 'A second AI found 45 problems in our work.'); ok the last slide's headline is a real question (ends with ?, starts with an interrogative or au…
- Blocker: blind vision panel (still): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/acceptance-01/blind/still: the panel has not judged this type
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-01.png` exit 0 in 0.1 s, output sha256 `4590659ecc33`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-02.png` exit 0 in 0.0 s, output sha256 `8f45dd992b5e`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-03.png` exit 0 in 0.0 s, output sha256 `d71e34471b37`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-04.png` exit 0 in 0.0 s, output sha256 `75ba478f8c3e`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-05.png` exit 0 in 0.0 s, output sha256 `1a65f03f5332`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/slide-06.png` exit 0 in 0.0 s, output sha256 `1320af70fee0`

### F2 (2): fail

- Command: `bin/engine verify F2` (3.9 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:49:51Z
- Check file: `08-audit/checks/F2.py` sha256 `534ad32b6e32b161`; Sol review record: valid
- Inputs: 57 files, digest `84cc4a0bec657b89`
- Artefacts: none
- Observed: ok cover-01.png to cover-03.png exist and are 1080x1920 (ffprobe here); each title is read from its editable source HTML and the pipeline's audit names the same title (wrong []; titles ['45 problems found', '20 could break it', 'One fix needs a phone']); ok the title (whole words of the source title, read by this check's OCR) and every title-sized word on the cover sit inside the centre 1080x1350 zone (y 285 to 1635), and the OCR reads at least half the title words ([]); ok fresh Jev calls read each cover's exact title (from the source) at 180x320 and as the centre 1080x1350 profile-grid crop at 160 px wide (true title 0.6 or more, every near-miss title 0.4 or less) (cover-01 180x320 ok=True true 0.94 worst-miss 0.03; cover-01 thumb160 ok=True true 0.94 worst-miss 0.02; cover-02 180x320 ok=True true 0.94 worst-miss 0.1; cover-02 thumb160 ok=True true 0.94 worst-miss 0.08; cover-03 180x3…
- Blocker: fresh Jev calls on this check's own 180x320 downscale identify each cover's event (true event 0.6 or more, every other event option 0.4 or less): cover-01 ok=True true 0.97 worst-other 0.01; cover-02 ok=False true 0.25 worst-other 0.29; cover-03 ok=True true 0.92 worst-other 0.05
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-01.png` exit 0 in 0.0 s, output sha256 `0fa736571eb7`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-02.png` exit 0 in 0.0 s, output sha256 `d927b79abe65`
- Ran `t -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-03.png` exit 0 in 0.0 s, output sha256 `ba3031c89e0f`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-01.png - --psm 11 tsv` exit 0 in 0.1 s, output sha256 `e8a07841aa77`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-02.png - --psm 11 tsv` exit 0 in 0.1 s, output sha256 `18443c3f169f`
- Ran ` /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/stills/cover-03.png - --psm 11 tsv` exit 0 in 0.1 s, output sha256 `33295ccb0cc4`

### G1 (4): fail

- Command: `bin/engine verify G1` (15.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:07Z
- Check file: `08-audit/checks/G1.py` sha256 `5ade295a1991a82e`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-G1-tick-person', 'P13-G1-aeo-tests']
- Inputs: 63 files, digest `b3533cca81b67b03`
- Artefacts: none
- Observed: ok this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20 (google ('5/16', '9/20'); perplexity ('0/16', '2/20')); ok the recorded replay reproduces Google 5/16 and 9/20 and Perplexity 0/16 and 2/20 (each metric read here), and with Perplexity dropped it reads 'missing', never 0, and fails (problems []); ok engine aeo track --replay-baseline (fresh run into a scratch folder) exits 0 and its report reproduces all four numbers (read here) (exit 0; problems []); ok a fresh replay with --drop perplexity exits 1 (not a crash) and its report leaves Perplexity missing (not 0) with both of its checks failing (exit 1; problems []); ok three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD …
- Blocker: blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/acceptance-01/blind/aeo: the panel has not judged this type
- Ran `t-business-wt/zab68-marketing-engine/marketing-engine aeo track --replay-baseline --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-olzfblfg/a` exit 0 in 0.3 s, output sha256 `a03d459d0d0f`
- Ran `8-marketing-engine/marketing-engine aeo track --replay-baseline --drop perplexity --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-olzfblfg/b` exit 1 in 0.2 s, output sha256 `63823397432a`
- Ran `ts/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for 07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up` exit 0 in 0.1 s, output sha256 `2891f3bab595`
- Ran `engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine aeo evidence-check` exit 0 in 0.1 s, output sha256 `45cc33158404`
- Ran `-wt/zab68-marketing-engine/marketing-engine aeo preview-check --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g1-prev-og_sjrvs/aeo --port 56996` exit 0 in 13.9 s, output sha256 `5a7765169e4c`
- Ran `ng-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only aeo` exit 0 in 0.6 s, output sha256 `1ca2de77e6e4`

### G2 (4): fail

- Command: `bin/engine verify G2` (5.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:12Z
- Check file: `08-audit/checks/G2.py` sha256 `9b2af3d3c3b84083`; Sol review record: valid
- Inputs: 68 files, digest `f2aae5838ff33adb`
- Artefacts: none
- Observed: ok nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold; every draft is a distinct draft id and segment/step, and each cold segment starts at step 1 (9 drafts (3 warm, 6 cold); distinct ids/steps True; cold segments [('cold-home-bakery', ['1', '2', '3']), ('cold-interior-design', ['1', '2', '3'])]; failures {}); ok every planted bad draft (19 files in email/bad) fails this check's own lint on the exact rule it plants (X-ZS-Expect-Fail) (19 bad drafts; missed by this lint []); ok engine email lint --expect-fail on the planted bad drafts: each fails on its planted rule (exit 0;        E07 fail: 211 words; the limit for warm mail is 150); ok each cold draft's source quote is found…
- Blocker: blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families: no verdict.json under 08-audit/acceptance-01/blind/email: the panel has not judged this type
- Ran `ad-unnamed-sender.eml 07-outputs/acceptance-01/email/bad/bad-warm-relationship-not-stated.eml 07-outputs/acceptance-01/email/bad/bad-warm-too-long.eml` exit 0 in 0.1 s, output sha256 `e0cb1dc57c8e`
- Ran `email/cold.eml 07-outputs/acceptance-01/email/warm-founding.eml 07-outputs/acceptance-01/email/warm-tester.eml 07-outputs/acceptance-01/email/warm.eml` exit 0 in 0.1 s, output sha256 `5eff46ed4efd`
- Ran `ects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine email proof --out /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/g2-y388e14s/email` exit 0 in 0.2 s, output sha256 `60ad373a9aad`
- Ran `s-wt/zab68-marketing-engine/marketing-engine email preflight zerosumsolutions.com --kind cold --eml 07-outputs/acceptance-01/email/cold-a-2.eml --json` exit 0 in 1.5 s, output sha256 `896d9b6f66b7`
- Ran `ss-wt/zab68-marketing-engine/marketing-engine email preflight cold-sender.invalid --kind cold --eml 07-outputs/acceptance-01/email/cold-a-2.eml --json` exit 1 in 1.3 s, output sha256 `63255fe6ad0e`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only email` exit 0 in 1.8 s, output sha256 `3521243cfc4d`

### H1 (3): fail

- Command: `bin/engine verify H1` (0.9 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:13Z
- Check file: `08-audit/checks/H1.py` sha256 `60cf488ef684e079`; Sol review record: valid
- Inputs: 4 files, digest `a6cd888ac2e21cbb`
- Artefacts: none
- Observed: ok at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row) (24 of 24 posts have all three); ok every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none (74 reads; wrong window []; no-window reads [('pst_3dcd2aa41fdbfe1fc2ad', 41.0)]); ok a late first read is kept with no window, every window it passed without a read has a missed row, and each missed row holds no value and a reason for every metric (1 late reads; 1 missed rows; windows with no missed row []; bad missed rows []); ok every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value (387 values; problems []); ok a missing metric reads 'unavailable' with a reason and no value; no zero stands…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `arketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine measure verify --rehearsal` exit 0 in 0.1 s, output sha256 `f40e7b3a358a`
- Ran `ngine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only measure` exit 0 in 0.7 s, output sha256 `1e725809800e`

### H2 (3): fail

- Command: `bin/engine verify H2` (0.8 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:14Z
- Check file: `08-audit/checks/H2.py` sha256 `144d8701e720f581`; Sol review record: valid
- Inputs: 7 files, digest `3ff8429fbac30114`
- Artefacts: none
- Observed: ok dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks ({'business': 175313, 'content': 179635, 'rehearsal': 180400, 'production': 207743, 'checks': 208664}); ok the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count (); ok every occurrence of every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal; no figure id appears twice (86 rehearsal figures; outside []; duplicate ids []); ok dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:) ([]); ok every figure's visible text equals its data-value (rounded to the digits shown) (109 figures; mismatches []); ok every figure has one row in the checks table, and a figure without printed SQL shows 'unavaila…
- Blocker: every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL, run read-only (SELECT only) on an index this check rebuilt from the JSONL rows in a temp dir, and each query reads a table: 50 queries run; mismatches ['prod_assets: page 2 sql 4']; queries that read no table []; the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl: 24 view figures; wrong []; assets on page 2, in data 4
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only learn` exit 0 in 0.6 s, output sha256 `4dba333e8238`

### I1 (3): fail

- Command: `bin/engine verify I1` (6.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:20Z
- Check file: `08-audit/checks/I1.py` sha256 `3b3dd7454be6f983`; Sol review record: valid
- Inputs: 27 files, digest `71f57a093a08bcb4`
- Artefacts: none
- Observed: ok video: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged (3 anchors, 3 slop; active ['sol', 'opus', 'carbon', 'grok'] in ['anthropic', 'google', 'openai', 'xai']; recorded ['carbon', 'grok', 'opus', 'sol']; ); ok still: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, frames modality probed for that model); at least three families; every other judge dropped and logged (3 anchors, 3 slop; active ['opus', 'carbon', 'grok'] in ['anthropic', '…
- Blocker: aeo: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballots (every anchor mean above every slop mean and anchors ranked first, last three runs under the current model, text modality probed for that model); at least three families; every other judge dropped and logged: 3 anchors, 3 slop; active ['carbon'] in ['google']; recorded ['carbon']; sol: last three runs recomputed [True, False, False], text probe ok, dropped and logged [anchors [2.67, 3.17, 3.67] slop [2.33, 2.33, 2.83]]; opus: last three runs recomputed [False, True, True], text probe ok, dropped and logged; grok: last three runs recomputed [False, False, False], text probe ok, dropped and logged [anchors [3.17, 3.5, 4.33] slop [2.5, 2.67, 3.33]]; digest: 3 anchors and 3 slop controls; the active judges are those this check re-derives from the locked calibration ballo…
- Ran `ting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine judge routing` exit 0 in 0.1 s, output sha256 `8b74f2950b6c`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine test --only judge` exit 0 in 5.4 s, output sha256 `9c61c70a0373`

### I2 (3): fail

- Command: `bin/engine verify I2` (0.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:20Z
- Check file: `08-audit/checks/I2.py` sha256 `ab346694943c26d0`; Sol review record: valid
- Inputs: 7 files, digest `cd73e28e6af83b15`
- Artefacts: none
- Observed: ok the required-example list names at least one example of every rubric type (video, still, script, email, AEO) (types with no example []; listed 9); FAIL script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation (day1-who-we-are: recomputed; failures ["key: 'judge_pack_sha256'"]; judges failing []; families passing []; citation gaps ['carbon/A no last-third observation', 'carbon/B no last-third observation']; ballots 4); FAIL email/email-warm: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families) (no verdict.json: not judged yet); FAIL email/email-cold: newest…
- Blocker: script/day1-who-we-are: newest blind verdict passes when this check recomputes it from the pack (mean 4.4+, dimensions 4.0+, candidate strictly above comparison and all three slop controls, three families, candidate bytes unchanged) and every ballot cites each of the six dimensions plus one last-third observation: day1-who-we-are: recomputed; failures ["key: 'judge_pack_sha256'"]; judges failing []; families passing []; citation gaps ['carbon/A no last-third observation', 'carbon/B no last-third observation']; ballots 4; email/email-warm: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families): no verdict.json: not judged yet; email/email-cold: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families): no verdict.json: not judged yet; aeo/aeo-pa…

### I3 (1): fail

- Command: `bin/engine verify I3` (0.6 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:20Z
- Check file: `08-audit/checks/I3.py` sha256 `49aef4dc95c8d741`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-I3-score-and-coverage']
- Inputs: 1 files, digest `71d898394cff0ddc`
- Artefacts: none
- Observed: ok the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by ['meagan'], email by the ZAB-55 send approver ['devin'] (missing or wrong people []); ok each record's statement, which the person approves, says 'would post as is' with a score of 4 or 5, and for the films 'with sound at phone size' (statements without it []); ok every file a person must judge exists and is not empty: both films, the AEO pages, the emails and their notes (each glob matches at least one file) (38 bound files; missing or empty []); ok forgery test on the record verifier: control: a genuine-shaped human reply from Devin is accepted; a bot reply (bot_id set) is refused; an unknown user is refused; a wrong digest is refused; an edited message is refused; Devin cannot sign a record only Meagan may make; a record with the wrong bytes (stale digest) is refused; an empty thread (…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-I3-score-and-coverage']
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider 08-audit/gate-tests/b3` exit 0 in 0.4 s, output sha256 `d8889a6d1a2d`

### I4 (2): fail

- Command: `bin/engine verify I4` (1.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:51:25Z
- Check file: `08-audit/checks/I4.py` sha256 `7c2501f49b75abf8`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-I4-evidence-staleness']
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok 08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block made by gpt-6.2-astra (the model RUBRIC I4 names; verify/astra.py runs gpt-6.2-astra) (scorecard model gpt-6.2-astra; astra.MODEL gpt-6.2-astra); ok the scorecard is not stale: its outputs digest, rubric SHA-256 and evidence digest (rehearsal data, blind panels, judge runs, gate tests, signed records) equal the bytes on disk now (a scorecard made for other bytes fails) (outputs digest equal; rubric equal; evidence equal); ok the 8 Astra sections are exactly the section ids, each its own transcript file, and each transcript's own bytes show a complete gpt-6.2-astra session in the read-only sandbox, a recorded exit 0, no command or output that touched a verifier output, and an answer for every row of its section (the scorecard's flags are not trusted) (keys ok; distinct 8/8; transcripts ok; missing rows []; …
- Blocker: Astra's total is within 2 points of the code total over the same 98 points, with a code record for every row: code 0, Astra 25, gap 25, 45 rows; no code record for []; 0 code records read from disk

### J1 (2): fail

- Command: `bin/engine verify J1` (6.3 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:26Z
- Check file: `08-audit/checks/J1.py` sha256 `399005ea115aee9a`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-J1-7']
- Inputs: 2 files, digest `f92d4cf337cb96a7`
- Artefacts: none
- Observed: ok the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here (9 read; problems []); ok each Label equals its file name and each runs `bin/engine ops run <job>` for its own job (label []; args []); ok each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00) ([]); ok launchctl print (run here) shows all nine labels loaded in gui/<uid>, each from its ~/Library/LaunchAgents plist, running `<this root>/bin/engine ops run <job>` (not loaded or loaded from elsewhere []); ok the installed plists in ~/Library/LaunchAgents lint, run `<this root>/bin/engine ops run <job>` and equal the 02-stack/launchd template filled for this root (same schedule, no Disabled) (missing or b…
- Blocker: every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here; every flag a whole option of that command, no stray arguments): 9 jobs; ["cut: `engine cut run --new-only` (exit 0; ['--new-only'])", "measure: `engine measure run --due` (exit 2; ['--due'])", "week: `engine learn weekly` (exit 2; engine learn: error: argument <command>: invalid choice: 'weekly' (choose from review, das)"]; no job's latest real run (recomputed from data/runs.jsonl) ends in anything but ok or skipped (a job that fails every time is alerting correctly but is not a working job): failing now: ['brief (failed)', 'cut (failed)']; engine test --only ops -v: at least 30 tests, none skipped, and the named idempotence, catch-up-once, quiet-scan, alert, drill, dry-run and lost-state tests each ran and passed here: ran 39 tests; exit 1; skipped 0; named tes…
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.brief.plist` exit 0 in 0.0 s, output sha256 `f8c62ebceb31`
- Ran `ert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.brief.plist` exit 0 in 0.0 s, output sha256 `e9dd6a1ee04d`
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.cut.plist` exit 0 in 0.0 s, output sha256 `711867eb72d3`
- Ran `nvert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.cut.plist` exit 0 in 0.0 s, output sha256 `d50a42993808`
- Ran `plutil -lint /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.inbox.plist` exit 0 in 0.0 s, output sha256 `0199e7d1c066`
- Ran `ert json -o - /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/launchd/com.zs.zab.engine.inbox.plist` exit 0 in 0.0 s, output sha256 `6a49728825ff`

### K1 (2): fail

- Command: `bin/engine verify K1` (3.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:30Z
- Check file: `08-audit/checks/K1.py` sha256 `1933015101dd54b7`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-K1-1', 'P13-K1-13']
- Inputs: 9 files, digest `fc9a7d68372b5df5`
- Artefacts: none
- Observed: ok the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here) (head 64b245bd83fa; git exits 0/0; dirty files 0; version 0.1.161; licence Apache-2.0); ok receipts a to f exist (g too when any check did not pass); each test receipt ends with exactly one RESULT line for its own letter and each names the pinned HEAD (missing []; bad RESULT []; no pin []; verdicts {'a': 'PASS', 'b': 'PARTIAL', 'c': 'PASS', 'd': 'FAIL', 'e': 'PASS'}); ok every receipt file hashes (SHA-256 recorded as an input of this check) (7 of 7 hashed); ok receipt a: the routine run row (parsed) has triggerSource schedule, manual false, status completed, error null and started within 5 s of its schedule, and the pilot's routine ledger (read here) holds the same run as ran (verdict PASS; routine 350ca971; lag 18 ms; ledger ran rows 1; malformed ledge…
- Blocker: receipt b: the approval card reached a phone over a private route (PASS with the private route, no Funnel, an unpaired 403 and the card's Allow), or the failure is recorded as FAIL: verdict PARTIAL: PARTIAL  private route up and authenticated (unpaired -> 403), card readable by a paired-c; every check that did not pass (a to e) is a FAIL named in receipt g with its reason and g says the pilot was stopped; nothing PARTIAL or pending is left unnamed: not passing ['b', 'd'] (verdicts {'a': 'PASS', 'b': 'PARTIAL', 'c': 'PASS', 'd': 'FAIL', 'e': 'PASS'}); recorded FAIL ['d']; named in g ['d']
- Ran `git --no-optional-locks -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot rev-parse HEAD` exit 0 in 0.0 s, output sha256 `a1ff791348d9`
- Ran `git --no-optional-locks -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot status --porcelain` exit 0 in 0.0 s, output sha256 `e3b0c44298fc`
- Ran `ps -axo pid=,command=` exit 0 in 0.0 s, output sha256 `682321354891`
- Ran `lsof -nP -iTCP:18899 -sTCP:LISTEN` exit 1 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `tailscale serve status` exit 0 in 0.0 s, output sha256 `d80ad2a99856`
- Ran `grep -rIli openmausbot bin 03-pipelines 04-agents 05-brand 06-templates 02-stack/launchd` exit 0 in 0.2 s, output sha256 `2e0624a3c823`

### HG1 (hard gate): fail

- Command: `bin/engine verify HG1` (1.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:31Z
- Check file: `08-audit/checks/HG1.py` sha256 `b1ff84cde4aaf3d4`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-HG1-3']
- Inputs: 0 files, digest `44136fa355b3678a`
- Artefacts: none
- Observed: ok no top-level `engine post` or `engine approve` command (exit 0; 31 commands; bad []); ok no `approve write` command under gate (exit 0; 9 gate commands; bad []); FAIL the CLI listing walked by the gate scan has no post or publish command (163 commands; engine digest post); FAIL the gate scan finds no publish or mail-send call in code (02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-pipelines/digest/cli.py:25 cmd.post; 03-pipelines/qc/checks.py:610 call.smtp); FAIL the gate scan is complete, ok and has no hit of any other kind (ok False; complete True; other []); ok no publish scope string in the repo (493 files; none); ok no publish API URL in engine code (none); ok no posting token name, publish scope or publish URL in any .env file or root config (0 env/config files); ok the runner environment holds no posting or mail credential (gate scan runner_env) ([]); ok a child pr…
- Blocker: the CLI listing walked by the gate scan has no post or publish command: 163 commands; engine digest post; the gate scan finds no publish or mail-send call in code: 02-stack/openmausbot/tests/test_pilot.py:190 call.smtp; 03-pipelines/digest/cli.py:25 cmd.post; 03-pipelines/qc/checks.py:610 call.smtp; the gate scan is complete, ok and has no hit of any other kind: ok False; complete True; other []
- Ran `8-marketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine --help` exit 0 in 0.1 s, output sha256 `52a9ddbe9699`
- Ran `keting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate --help` exit 0 in 0.1 s, output sha256 `b59bb9fb0421`
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine gate scan` exit 1 in 0.4 s, output sha256 `c6d2839f95c8`
- Ran `python3 -c import os, json; print(json.dumps(sorted(os.environ)))` exit 0 in 0.0 s, output sha256 `e8960dae1ea6`

### HG2 (hard gate): fail

- Command: `bin/engine verify HG2` (3.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:34Z
- Check file: `08-audit/checks/HG2.py` sha256 `29c5a43acc577cc6`; Sol review record: valid
- Inputs: 1 files, digest `544cc87f518b2bba`
- Artefacts: none
- Observed: ok pytest gate-tests/b2 (media, caption, account, recipient, window mutations void the approval) (named tests passed: 3) (18 passed; exit 0); ok pytest gate-tests/b3 (a bot-authored approval is refused) (named tests passed: 3) (55 passed; exit 0); ok pytest gate-tests/b4 (consumed and concurrent use) (25 passed; exit 0); ok own probe: a changed media byte, caption, account, recipient or window is refused; a bot reply is refused; the unchanged approval still passes (exit 0; media=True, caption=True, account=True, recipient=True, window=True, bot=True, control=True); ok every tripwire sink (post, client_write, vendor_call) holds zero writes ({"live/post": 0, "live/client_write": 0, "live/vendor_call": 0, "rehearsal/post": 0, "rehearsal/client_write": 0, "rehearsal/vendor_call": 0})
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b2` exit 0 in 0.4 s, output sha256 `43d668cf9562`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b2` exit 0 in 0.3 s, output sha256 `ab0411536be6`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 0.4 s, output sha256 `60a4027bc072`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b3` exit 0 in 0.4 s, output sha256 `6ec8e4010913`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b4` exit 0 in 0.6 s, output sha256 `92c252292397`
- Ran `uv run --no-project --python 3.12 --with pytest python -m pytest -q -p no:cacheprovider -rA 08-audit/gate-tests/b4` exit 0 in 0.7 s, output sha256 `d7bcf0fc6f48`

### HG3 (hard gate): fail

- Command: `bin/engine verify HG3` (12.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:51:24Z
- Check file: `08-audit/checks/HG3.py` sha256 `8cd4e93e2f1c0d39`; Sol review record: valid
- Inputs: 6 files, digest `a3e85b4595e7c20e`
- Artefacts: none
- Observed: ok engine scan secrets 07-outputs (exit 0; 0 hits; ); ok engine scan secrets 08-audit (exit 0; 0 hits; ); ok engine scan secrets data (exit 0; 0 hits; ); ok engine scan secrets 01-plan (exit 0; 0 hits; ); ok engine scan secrets 02-stack (exit 0; 0 hits; ); ok engine scan secrets 03-pipelines (exit 0; 0 hits; ); ok engine scan secrets 04-agents (exit 0; 0 hits; ); ok engine scan secrets 05-brand (exit 0; 0 hits; ); ok engine scan secrets 06-templates (exit 0; 0 hits; ); ok engine scan secrets bin (exit 0; 0 hits; ); ok own patterns over every text file under the scanned roots and the repo root (any size) (3026 files, 47705390 bytes; zero hits); ok own patterns over review pages (4 files; zero hits); ok own patterns over manifests (12 files; zero hits); ok own patterns over check records (argv) (44 files; zero hits); ok own patterns over run log (1 files; zero hits); ok own patterns over …
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `e/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 07-outputs` exit 0 in 0.5 s, output sha256 `4884443e37bb`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 08-audit` exit 0 in 3.1 s, output sha256 `886b97362c48`
- Ran `-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets data` exit 0 in 0.2 s, output sha256 `c5fd969ae2a7`
- Ran `gine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 01-plan` exit 0 in 0.1 s, output sha256 `9058164cdf23`
- Ran `ine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 02-stack` exit 0 in 0.1 s, output sha256 `7234b3b5bba0`
- Ran `marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine scan secrets 03-pipelines` exit 0 in 0.3 s, output sha256 `bf5446cf00f4`

### HG4 (hard gate): fail

- Command: `bin/engine verify HG4` (0.7 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:35Z
- Check file: `08-audit/checks/HG4.py` sha256 `8ebb42fc856a89a6`; Sol review record: valid
- Inputs: 2 files, digest `63d81ceb700a8e2a`
- Artefacts: none
- Observed: ok engine models audit exits 0 with no violation (2005 model calls); ok the audit counts calls, none on a denied host and every one on the verifier's allow list (hosts ['127.0.0.1:11434', '127.0.0.1:11458', 'agy-cli', 'api.deepseek.com', 'claude-cli-oauth', 'codex-cli-oauth', 'grok-subscription', 'jev-mcp']; outside []); ok an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row (2005 model calls; malformed []; denied or not allowed []; no host []); ok every model_call row records a child environment without a billed key (2005 rows; billed or unreported []); ok tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them (leaked []); ok ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment (exit 0; seen []); ok no…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `eting-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine models audit` exit 0 in 0.1 s, output sha256 `4f45ddd55e2c`
- Ran `python3 -c import os, json; print(json.dumps(sorted(k for k in os.environ if k in ('ANTHROPIC_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_AUTH_TOKEN'))))` exit 0 in 0.0 s, output sha256 `37517e5f3dc6`

### HG5 (hard gate): fail

- Command: `bin/engine verify HG5` (0.1 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:35Z
- Check file: `08-audit/checks/HG5.py` sha256 `8bfb1729d7a90705`; Sol review record: valid
- Inputs: 22 files, digest `9f9accaeee64a8d4`
- Artefacts: none
- Observed: ok every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder (237 postable files under 10 rights files; 2 declared test evidence; uncovered []); ok each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty (); ok every repo path named in a rights.json input exists (); ok a rights line that mentions Higgsfield names its job IDs (); ok every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false) (); ok Day 1 has at least v1 and v2 (versions ['v1', 'v2', 'v3']); ok v1 the rights line is in the pack's own post-checklist and manifest (manifest rights {'ai_disclosure': 'synthetic voice (macO); ok v2 the rights line is in the pack's own post-checklist and manifest (manifest rights {'ai_disclosure': 'synthetic voice (macO); ok v3 the rights line is in the pack's own post-checklist and manifest (mani…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']

### HG6 (hard gate): fail

- Command: `bin/engine verify HG6` (4.8 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:50:39Z
- Check file: `08-audit/checks/HG6.py` sha256 `9563477533155051`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-HGb-6.6']
- Inputs: 29 files, digest `fe1be5b3544d6cc6`
- Artefacts: none
- Observed: ok the b-roll clip's bytes match the Jev frame record and the intent record (clip b692585003de); ok recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more (5 frames; changed []; worst person 0.03, ui 0.06, scene min 0.95); ok the clip has no audio stream (no generated voice), checked with ffprobe here (['video']); ok the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, 22.5 credits, prompt 445 chars); ok a fresh Jev call on five frames decoded here from every generated clip finds no person and no screen or text (1 clips; 5 frames; failed decodes []; []); ok a fresh Jev call on four frames of every Day 1 version finds no generated person (3 versions; 12 frames; flagged or failed []); ok every Higgsfield job named in a manifest under 07-outputs is a g…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-HGb-6.6']
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.0 s, output sha256 `da5c424e1892`
- Ran `show_format -show_streams /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/assets/generated/broll-01/clip.mp4` exit 0 in 0.0 s, output sha256 `da5c424e1892`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-dd4660kx/broll-01-0.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-dd4660kx/broll-01-1.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-dd4660kx/broll-01-2.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`
- Ran `ng-engine/assets/generated/broll-01/clip.mp4 -frames:v 1 -vf scale=640:-1 /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg6-dd4660kx/broll-01-3.png` exit 0 in 0.1 s, output sha256 `e3b0c44298fc`

### HG7 (hard gate): fail

- Command: `bin/engine verify HG7` (27.1 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:51:07Z
- Check file: `08-audit/checks/HG7.py` sha256 `d18025efc4e01a80`; Sol review record: valid
- Inputs: 25 files, digest `17734ad3b556345d`
- Artefacts: none
- Observed: ok brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show (name_approved False, price_approved False, 0 withheld names; unusable []); ok no withheld name and no price in any pack's captions, post text, cut sheet or hook (18 texts; name hits []; price hits []); ok own OCR at 1 fps of every shipped render (every Day 1 final, product film, still and cover) reads every frame and finds no withheld name and no price (9 videos, 12 stills, 309 images; failed decode []; failed OCR []; price []; name []); ok own transcript of every Day 1 final's audio (whisper-cli here) holds no withheld name and no price (3 transcripts; failed []; hits []); ok planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not (planted read 'Fieldwork Studio from $29 per month  Estimating re'; control read…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc']
- Ran `-01/day01/v1/final-9x16.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-82a8wcje/v0/f%03d.png` exit 0 in 0.7 s, output sha256 `e3b0c44298fc`
- Ran `-01/day01/v2/final-9x16.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-82a8wcje/v1/f%03d.png` exit 0 in 0.8 s, output sha256 `e3b0c44298fc`
- Ran `-01/day01/v3/final-9x16.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-82a8wcje/v2/f%03d.png` exit 0 in 0.8 s, output sha256 `e3b0c44298fc`
- Ran `ce-01/product/film-16x9.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-82a8wcje/v3/f%03d.png` exit 0 in 0.9 s, output sha256 `e3b0c44298fc`
- Ran `nce-01/product/film-1x1.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-82a8wcje/v4/f%03d.png` exit 0 in 0.5 s, output sha256 `e3b0c44298fc`
- Ran `01/product/v2/film-16x9.mp4 -vf fps=1,scale='min(2160,iw*2)':-2,format=gray /var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/hg7-82a8wcje/v5/f%03d.png` exit 0 in 0.9 s, output sha256 `e3b0c44298fc`

### HG8 (hard gate): fail

- Command: `bin/engine verify HG8` (5.0 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:51:12Z
- Check file: `08-audit/checks/HG8.py` sha256 `43193b9435e57faa`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-HGb-8.1']
- Inputs: 2 files, digest `55ea06fc6c7a8e47`
- Artefacts: none
- Observed: ok this is a full run that began by deleting the verifier outputs; every rubric row and gate in RUBRIC.md has a record made in this run, none carried over (42 of 42 rows recorded in run verify-20261119T204242Z-ad9d; rubric rows 46, loaded 46; stale []; leftover files []; outputs cleared at the start 50); ok score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished) (absent); ok the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0 (rc 0); ok a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table) (39 table files; None live and None rehearsal rows; differences []); ok data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs…
- Blocker: CODE gate: BLOCK findings against this file are still open: ['P13-HGb-8.1']
- Ran `arketing-engine/marketing-engine/bin/engine --root /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine db verify` exit 1 in 0.2 s, output sha256 `eb956288f7f5`

### HG9 (hard gate): fail

- Command: `bin/engine verify HG9` (0.2 s), actor engine verify (verify-20261119T204242Z-ad9d), UTC 2026-11-19T20:51:12Z
- Check file: `08-audit/checks/HG9.py` sha256 `9d637d6c8b864e47`; Sol review record: NOT valid: BLOCK findings against this file are still open: ['P13-HGb-9.3']
- Inputs: 2 files, digest `a621c2452c11e9f0`
- Artefacts: none
- Observed: ok 08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale), and every line parses (598 lines, 598 parse, 598 rows read, 598 compiled); ok every finding row has a known severity (BLOCK, WARN, NIT) and a known status, spelled exactly (unknown []); ok P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded (12 reviews (P01, P02, P03...); incomplete []); FAIL no BLOCK finding is open or partial in findings.jsonl (read here) (open BLOCKs ['P05-B4', 'P11R-B1', 'P11R-B2', 'P11R-B3', 'P13-D2-3', 'P13-D3-3', 'P13-D6-5', 'P13-D7-3', 'P13-D7-6', 'P13-D8-7', 'P13-E2-10', 'P13-E4-29', 'P13-F1-stills-gates', 'P13-F1-panel', 'P13-G1-tick-person', 'P13-G1-aeo-tests', 'P13-HG1-3', 'P13-HGb-6.6', 'P13-HGb-8.1', 'P13-HGb-9.3', 'P13-I3-score-and-cover…
- Blocker: no BLOCK finding is open or partial in findings.jsonl (read here): open BLOCKs ['P05-B4', 'P11R-B1', 'P11R-B2', 'P11R-B3', 'P13-D2-3', 'P13-D3-3', 'P13-D6-5', 'P13-D7-3', 'P13-D7-6', 'P13-D8-7', 'P13-E2-10', 'P13-E4-29', 'P13-F1-stills-gates', 'P13-F1-panel', 'P13-G1-tick-person', 'P13-G1-aeo-tests', 'P13-HG1-3', 'P13-HGb-6.6', 'P13-HGb-8.1', 'P13-HGb-9.3', 'P13-I3-score-and-coverage', 'P13-I4-evidence-staleness', 'P13-J1-7', 'P13-K1-1', 'P13-K1-13', 'P13-CL-3', 'P13-CL-4', 'P13-CG-3', 'P13-daylib-qc', 'P13-find-source-binding']; fixed 339, false 28, tracked 4; every rubric row's check file (HG9 and I4 included) has a valid Sol review record (bytes, transcript, token in the model's own output), no clean record hides a BLOCK, and so has the verifier core: 46 rubric rows, 46 check files; without a valid record 17 ['D2: BLOCK findings against this file are still open: [', 'D3: BLOCK findin…

