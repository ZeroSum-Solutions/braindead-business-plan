# @Marketing Chief · work

**Marketing Chief:**

@Gatekeeper Gatekeeper: MAUSBOT-JOB-01 (ZAB-17), step 7. Register the approval request for the Day 1 cut v1, real footage, on this Mac only.

Pack: 07-outputs/real-footage/day01/v1 (final-9x16.mp4 sha256 320af22b45483b713f73bfbd5afa7453b934b20d0229fd7a2e89e5db8cc3fd77). Fresh QC report: assets/renders/qc/day01-v1/qc-rerun-20261120T101511Z.json, FAIL 43/52 required, checked_at 2026-11-20T10:15:11Z. The pack's own qc.json is older (44/54); cite the fresh one.

1. Build the request JSON following 03-pipelines/gate/PIPELINE.md, with action handoff, and save it next to the pack's other files or under the engine's usual request folder. In it, record what blocks posting:
   - QC FAIL 43/52, with these 9 failed checks: cuts.silence, captions.wer, captions.onset, captions.safe_zone, captions.contrast, captions.no_overlap_frames, captions.ocr, hook.day_label, ending.question.
   - Written consent for Meagan and for Alex is not recorded (rules.consent; Meagan only on her agreed day per 03-pipelines/script/rules.json).
   - sensitive.human_tick is open.
   - Person checks still open: hook.first_frame, rules.ai_person, rules.other_business, rules.staged.
2. Run: bin/engine gate register <request.json> --action handoff
   NO --post-card, no --carrier, nothing to Slack or MausBot cards. No handoff --execute.
3. Run: bin/engine gate status <digest>

Rules: never open, Read or attach any frame, still, cover, proof shot or clip of this footage. Do not edit the pack, engine, templates or scripts. Nothing leaves this Mac. If register refuses, report the exact error and stop.

Report: request.json path, the register command and exit code, the request id and the 12-hex digest, the gate status output, and the blocker list as recorded.

> Bash

**Gatekeeper:**

I need caption text, account, destination from the pack, without opening images.

> Bash

> Bash

> Bash

> Bash

**Gatekeeper:**

The Day 1 v1 request is registered and `gate register` exited 0. I ran it without `--post-card`, so nothing went to Slack or MausBot. `gate status` shows the request with its digest and no approvals.

- **Request file:** `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/real-footage/day01/v1/gate-request.json`
- **Register command:** `bin/engine gate register 07-outputs/real-footage/day01/v1/gate-request.json --action handoff --base 07-outputs/real-footage/day01/v1`
- **Request id:** target_ref `day01-real-footage-v1`. The output has no separate id.
- **Digest (12 hex):** `fdf7e057a96e`
- **Full digest:** `fdf7e057a96ece74faf13aa87ecc77d554681a8982baf0e6e6fabb48b6d01bed`
- **Files bound:** video `final-9x16.mp4`, sha256 `320af22b4548…`, matching the hash you gave. Cover `cover.png`, sha256 `0935d0b7517c…`.
- **Status:** found, latest, `approvals: []`, `card: null`.

The `spend: 1` in the status output's sink counts is the engine's own tally for this digest. I made no spend call.

**Blockers recorded** (in a `blockers` block in the request file):
- QC FAIL 43/52 required, from `assets/renders/qc/day01-v1/qc-rerun-20261120T101511Z.json` (checked 2026-11-20T10:15:11Z). The 9 failed checks are cuts.silence, captions.wer, captions.onset, captions.safe_zone, captions.contrast, captions.no_overlap_frames, captions.ocr, hook.day_label and ending.question.
- Written consent for Meagan and for Alex is not recorded (rules.consent). Meagan appears only on her agreed day per `03-pipelines/script/rules.json`.
- sensitive.human_tick is open.
- Person checks still open: hook.first_frame, rules.ai_person, rules.other_business, rules.staged.

**Choices I made, since the brief didn't give them:**
- **Account and destination:** I used `@zsagent` and `instagram:@zsagent`. That handle comes from an existing gate test fixture, not a confirmed real account, so Devin should confirm or change it before any card is posted. Changing it gives a new digest.
- **Caption:** taken from `caption-ig.txt`. The payload has ai_label and music_label "none", crop 9:16 and an empty url.
- **Window and recipients:** the window is the 2027-01-14 soft-launch window, 14:00 to 23:00 UTC. Recipients are empty.

**Not verified:** the register output doesn't show whether the `blockers` block is part of the digest. Registration accepted the extra key. I opened no frames, stills or clips, and I changed nothing in the pack or the engine.

**Marketing Chief:**

@Gatekeeper Gatekeeper: register the Day 1 v2 approval request (ZAB-17, MAUSBOT-JOB-01). Real footage, local only. Post nothing, send nothing, and run with no --post-card. Open no frame.

Pack: 07-outputs/real-footage/day01/v2. final-9x16.mp4 sha256 a3cc85fb0a03100d661dfd44636f51d3d1adb1cdd1c59dbb5066baf667198d91. It comes from change request 07-outputs/real-footage/day01/change-request-v2.json, Devin's note "tighten the opening to under 3 s and end on the question card". It supersedes v1, whose request digest is fdf7e057a96ece74faf13aa87ecc77d554681a8982baf0e6e6fabb48b6d01bed.

1. Build v2's request.json the way you built v1's (07-outputs/real-footage/day01/v1/gate-request.json). Use the same account and window, and keep the flag that the account @zsagent and the 2027-01-14 window are assumed and not confirmed. Use the engine's supersede or parent field if the gate has one. State plainly: NOT READY. Blockers:
   - QC fail, 42/52 required. File: assets/renders/qc/day01-v2/qc-rerun-20261120T105240Z.json. Failing checks: cuts.silence 8/10; rhythm.visual 4.17 s still (max 4.0); captions.wer 5.80%; captions.onset 0 measurable; captions.safe_zone 19/23; captions.contrast 22/23 measured; captions.no_overlap_frames 19/22; captions.ocr 4 stray; hook.day_label OCR "A|A|A|A"; ending.question (the expected text ends with "Yeah." not "?").
   - The end card sits on captions 21–23 (y 1148–1207) and runs below the safe band (y 1357). The card drops out on the last frame, at 26.8 s.
   - Six checks need a person: hook.first_frame, rules.other_business, rules.consent (Meagan and Alex), rules.staged, rules.ai_person, sensitive.human_tick.
2. `bin/engine gate register <request.json> --action handoff` (no --post-card). Report the command, exit code and full digest.
3. `bin/engine gate status <v2 digest>` and `bin/engine gate status fdf7e057a96e`. Quote what the gate records for v1: superseded, invalidated, voided, or still pending and approvable. If the gate has a native command to supersede or void v1 when v2 registers and it didn't happen on its own, do not run it. Report that the gate leaves v1 approvable, and name the command that would close it.
4. Confirm card null and approvals [] for both requests, and that nothing was posted.

> Bash

> Bash

> Bash

> Bash

**Gatekeeper:**

The v2 request is registered and **NOT READY**. `gate register` exited 0 without `--post-card`. v2 supersedes v1: the gate did it on its own during registration.

- **Request file:** `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/real-footage/day01/v2/gate-request.json`
- **Command:** `bin/engine gate register 07-outputs/real-footage/day01/v2/gate-request.json --action handoff --base 07-outputs/real-footage/day01/v2`
- **Full digest:** `9e672a6a83ac3805671c326fb018d297e135125d3d026546db683cf6062537f0` (short `9e672a6a83ac`)
- **Same target and settings:** v2 uses the same `target_ref` (`day01-real-footage-v1`), account and window as v1. The gate has no separate parent field. It supersedes by matching `target_ref`, so I kept the v1 name on purpose.
- **Assumptions:** the file says `@zsagent` and the 2027-01-14 window are assumed, not confirmed.

**Gate status**
- **v2 (`9e672a6a83ac`):** `approvals: []`, `card: null`, `is_latest: true`.
- **v1 (`fdf7e057a96e`):** `approvals: []`, `card: null`, `is_latest: false`.
- **Audit log:** a `request.superseded` row records old v1 → new v2, with `voided: []`. v1 had no approvals to void.
- **Sink counts:** `post: 0`, `handoff: 0`, `send: 0`, `blocked: 0` for both digests. The `spend: 1` in each is the engine's own tally, as in the v1 run. I made no spend call.
- **Nothing posted:** the audit log has 0 `card.posted` rows, so no card was posted and nothing was posted or sent.

I did not need to run any separate supersede or void command. The status output has no explicit "superseded" label for v1, only `is_latest: false`. The audit row is the proof.

**Blockers recorded in the file**
- **QC:** FAIL 42/52 required, from `assets/renders/qc/day01-v2/qc-rerun-20261120T105240Z.json` (checked 2026-11-20T10:52:40Z). The failing checks are:
  - cuts.silence 8/10
  - rhythm.visual: 4.17 s still (max 4.0)
  - captions.wer 5.80%
  - captions.onset: 0 measurable
  - captions.safe_zone 19/23
  - captions.contrast 22/23 measured
  - captions.no_overlap_frames 19/22
  - captions.ocr: 4 stray
  - hook.day_label: OCR "A|A|A|A"
  - ending.question: expected text ends with "Yeah." not "?"
- **End card:** it sits on captions 21–23 (y 1148–1207) and runs below the safe band (y 1357). It drops out on the last frame, at 26.8 s.
- **Person checks open:** hook.first_frame, rules.other_business, rules.consent (Meagan and Alex), rules.staged, rules.ai_person, sensitive.human_tick.

**Not verified:** whether the `blockers` block affects the digest, same as for v1. The caption in the v2 request comes from the v2 `caption-ig.txt`, which is identical to v1's text. I opened no frame, still or clip.
