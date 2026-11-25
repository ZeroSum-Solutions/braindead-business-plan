# MAUSBOT-JOB-01 Day 1 founder video

**User:**

Day 1 founder video from the indexed phone footage (edit B source clips), use the best recipe from PLAYBOOK.md, hand to Story Miner, Video Editor, Motion Designer, QC Judge and Gatekeeper; end at an approval pack for Devin; do not post or send.

Job MAUSBOT-JOB-01. You lead it: plan it, hand each part to the right teammate, check what comes back, and finish with one report. Do the work through teammates; do not do their parts yourself.

Where things are (all paths relative to the marketing-engine folder, your working folder):
- Footage index: 07-outputs/phone-edits/footage-index.json (clips and the edit B segment lists). Rights and consent: 07-outputs/phone-edits/rights.json. Intake spec: 07-outputs/phone-edits/intake-spec.json.
- Edit B source clips: IMG_0311, IMG_0285, IMG_0286, IMG_0310, IMG_0309.
- PLAYBOOK.md section 3B (edit B, "56 days left") and section 2 (recipes). WORKFLOW.md: 09-mausbot/WORKFLOW.md (stage 4 has the real-footage commands).
- Engine help: bin/engine cut --help, bin/engine cut assemble --help, bin/engine cut recipes.

Lane and privacy (hard rules):
- Use lane real-footage, day 1, for every cut command: --lane real-footage. Never touch 07-outputs/acceptance-01.
- Every cut run and revise uses --local-only. No frame, clip or draft leaves this Mac. No Higgsfield, no paid model calls, no Slack card (gate register without --post-card).
- Do not run `bin/engine judge asset` (a calibration job owns data/judgements.jsonl). QC is `bin/engine qc run <pack>`.
- Do not post, send, or contact anyone. The end state is a local approval pack for Devin.

Content limits from PLAYBOOK 3B and rights.json (Story Miner checks these against the transcript):
- Leave out the "50K per month" money claim (IMG_0285), "1,500 cards" and "19 years", and every identifying detail of the lead (IMG_0308, IMG_0309, IMG_0310). Choose --range values that leave them out.
- Meagan and Alex have consent pending (IMG_0285, IMG_0286). Their parts may be cut in for review, but the pack must say posting is blocked until both give a written yes.

Steps (who does what is your call; this is the order the engine needs):
1. Assemble: bin/engine cut assemble --day 1 --lane real-footage --clips <clips> --range <STEM=start-end> ... --transcript. It converts the HDR originals to SDR on this Mac, keeps recorded order, and writes assets/raw/real-footage/day-01/transcript.txt.
2. Script: a script-v1 file whose lines are verbatim words from transcript.txt (no invented words), hook of 7 words or fewer, ending {type: question, line: <the question line>}. Put it in with bin/engine cut script <file> --day 1 --lane real-footage. Shape: assets/raw/day-01/script.json.
3. Recipe: PLAYBOOK 3B names R1 verdict-first, which is not selectable yet (bin/engine cut recipes). Pick the best selectable format and layers and write down why.
4. Cut v1: bin/engine cut run --day 1 --lane real-footage --local-only [--recipe ...]. Pack: 07-outputs/real-footage/day01/v1.
5. Motion check: the hook is up by 0.5 s and still there at 1.5 s; captions sentence case, 56 px or more, 2 lines at most, contrast 4.5:1 or more; the end question card shows.
6. QC: bin/engine qc run 07-outputs/real-footage/day01/v1 [--recipe ...]. Record every failed check with its reason.
7. Gate: build the approval request for the v1 pack and run bin/engine gate register <request.json> --action handoff (no --post-card). Record what blocks posting (consent, the sensitive human tick).

Done when: 07-outputs/real-footage/day01/v1 holds the pack (final-9x16.mp4, review.html, qc.json, rights.json, manifest.json), the gate request is registered locally, and your report lists each teammate's result, any failure with its reason, and what Devin must do before anything is posted. If a step fails, say which, why and what you tried. Do not hide a failure.

**Marketing Chief:**

Planning Day 1: reading the playbook, footage index and rights first, then handing each step to the teammate who owns it.

> Bash

> Bash

> Bash

> Bash

> Bash

> Bash

**Marketing Chief:**

Plan is set; now loading the hand-off tool to brief Story Miner first (ranges, assemble, transcript check, script).

> ToolSearch

> mcp__agents__coordinate_bots

> Sent to Story Miner

**Marketing Chief:**

Nothing is cut yet. I've handed the first two steps to Story Miner, in its own thread #MAUSBOT-JOB-01 · Day 1 ranges, assemble, script. Those steps are:

- **Assemble:** join the five edit B clips into the Day 1 source. It starts from the edit B segment list and changes the time ranges if needed so these stay out: the "50K per month" claim, "1,500 cards", "19 years" and anything that identifies the lead.
- **Check:** confirm against the transcript, word by word, that none of that made it in.
- **Script:** use only words from the transcript, with a hook of 7 words or fewer, and end on a question that was actually said. Then load the script into the Day 1 folder.

The rest goes out one step at a time, each only after I've checked the files from the step before:

1. **Video Editor** cuts v1, on this Mac only.
2. **Motion Designer** checks the hook timing, the captions and the end card.
3. **QC Judge** runs QC on the v1 pack.
4. **Gatekeeper** registers the approval request on this Mac only, with no Slack card.

**Recipe:** PLAYBOOK names R1 verdict-first for this edit, but the engine can't use it yet because it has no "Two days earlier" time card. I'm using the default daily format instead, and I'll check with Video Editor that it handles a story this long. I'm adding the corner day label (R5) and keeping the one existing silence before "I need help" (R6). I'm leaving out the loop ending, because this video ends on a question.

**Before anything is posted:** Meagan and Alex appear in clips IMG_0285 and IMG_0286, and both still need to give a written yes. A person also has to tick the sensitive-content check by eye, because no frames leave this Mac for the automatic one. I'll put both in the final report with the approval details.

> Story Miner replied

> Resumed with Story Miner results, reviewing

> Bash

**Marketing Chief:**

Story Miner's files are confirmed: the transcript has none of the forbidden words, and the script is loaded into the Day 1 folder. Handing the v1 cut to Video Editor now.

> mcp__agents__coordinate_bots

> Sent to Video Editor

> Video Editor — failed: Only the OpenMausBot app on this computer can let a bot use it. Open the app here, or let the bot work in its own browser or on a cloud desktop instead. Check it in the Screen pane

**Marketing Chief:**

Steps 1 and 2 are done and I checked the files: a search of the transcript finds none of the forbidden words. The v1 cut is now with Video Editor, in #MAUSBOT-JOB-01 · Day 1 cut v1. Nothing has been posted or sent.

**What Story Miner did:**
- **Assembled the Day 1 source** from 11 time ranges in four clips: IMG_0311, IMG_0285, IMG_0286 and IMG_0309. It runs 50.9 s.
- **Dropped IMG_0310 entirely.** Both of its edit B spans carried "1,500 cards", "19 years" and the lead's business, so it was the only way to keep them out. That leaves out about 11 s of the original edit B.
- **Wrote and loaded the script**, using only words from the transcript:
  - Hook: "Oh my gosh, that was... Terrible." (the real reaction after the call).
  - Ending question: "You want to direct our social media campaign?", the only question spoken in the footage.

**Engine problems it worked around:**
- **HDR conversion failed** on IMG_0309, IMG_0310 and IMG_0311. Story Miner repackaged each clip and converted it again with the same Mac tool, so nothing left this Mac.
- **A working folder the engine expected was missing** for this lane, so it created it.

Both are engine bugs, and I'll include them in the final report.

**Risks I've asked Video Editor and QC to watch:**
- **Order:** the hook is from Nov 19 and the ending question is from Nov 17, so neither is in recorded order. PLAYBOOK's verdict-first recipe allows that only with a labelled rewind ("Two days earlier"), which the engine can't add yet. QC may fail the cut on this.
- **Hook length:** the spoken hook runs about 3 s and may need a word-for-word trim.
- **Day count:** Devin says "58 days" on camera, but PLAYBOOK labels this video "56 days left". Motion Designer will settle the day label.

**Consent:** Meagan and Alex are in the first 28.3 s of the cut, and the engine has already marked it as not postable. Posting stays blocked until both give a written yes.

Still to run, in order: the motion check (Motion Designer), QC (QC Judge), then registering the approval on this Mac with no Slack card (Gatekeeper).

> Resumed with Story Miner, Video Editor results, reviewing

**Marketing Chief:**

Video Editor's run failed before it did anything: no commands ran, so there is no cut. It's the same error that stopped Gatekeeper's runs last night. Retrying once.

> ToolSearch

> mcp__agents__retry_thread

> Retried Video Editor's thread #MAUSBOT-JOB-01 · Day 1 cut v1

> ToolSearch

> mcp__agents__wait_until

**Marketing Chief:**

The job is stuck at the cut. Nothing has been posted or sent, and there's no approval pack yet.

**Done (step 1, assemble; step 2, script).** Story Miner built the Day 1 source and loaded the script. I checked the files: the transcript, the 50.9 s assembled video and the script are all in `assets/raw/real-footage/day-01/`. A search of the transcript finds none of "50K", "1,500", "19 years", "greeting" or "card".
- Clip IMG_0310 was dropped entirely, because both of its spans carry the lead's business details.
- Hook: "Oh my gosh, that was... Terrible." Ending question: "You want to direct our social media campaign?"
- Story Miner hit two engine bugs and worked around both. The HDR-to-SDR conversion failed on IMG_0309, IMG_0310 and IMG_0311; it repackaged them with ffmpeg and converted them again on this Mac. A work folder for this lane was missing; it created it.

**Failed (step 4, cut v1).** Video Editor's run stopped before it did anything: no commands ran and no pack exists. The error was that only the OpenMausBot app on this computer can let a bot use it, the same error that stopped Gatekeeper's two approval cards last night. I restarted the run once, telling it the job is commands only and needs no screen. It is running now, but I won't get its result automatically.

**Not started, in order:** Motion Designer's motion check, QC Judge's QC run and Gatekeeper's local gate register. Each waits on the v1 pack.

**Decisions I made:**
- **Format:** the default daily format, plus the corner day label and the one existing silence before "I need help". PLAYBOOK's verdict-first recipe can't be used yet because the engine has no "Two days earlier" time card. No loop ending, because the video ends on a question.
- **Risk QC may flag:** the hook (Nov 19) and the ending (Nov 17) are out of recorded order, and the hook runs about 3 s against a 1.5 s hold.
- **Day count:** you say "58 days" in the footage, but PLAYBOOK labels this video "56 days left". Motion Designer will pick the day label.

**What you need to do:**
1. Check that the OpenMausBot app on this Mac lets bots run. If Video Editor fails again with the same error, that setting is the cause and only you can change it.
2. Message me here once Video Editor's thread #MAUSBOT-JOB-01 · Day 1 cut v1 finishes, and I'll take it through the motion check, QC and the local gate register to the approval pack.
3. Before anything is posted: Meagan and Alex each give a written yes (they're in the first 28.3 s), someone ticks the sensitive-content check by eye after watching every frame on this Mac, and you approve on the gate card.

**User:**

MAUSBOT-JOB-01, rerun (one rerun only). The setup cause is fixed:
- Video Editor and Motion Designer now run with computer control off (team file 09-mausbot/zs-marketing-team.yaml, applied; `team apply --check` reports no changes). The "Only the OpenMausBot app on this computer can let a bot use it" error came from computer: local. Their work is bin/engine only.
- Engine: `cut assemble` now falls back to copying the first video and audio track before avconvert when the direct conversion fails, and the transcript step no longer needs a v1 work folder. Story Miner's day 1 source stays as it is; do not assemble again.

Continue the same job from step 4 (cut v1) through step 7 (local gate register), with the same brief and hard rules as above: --lane real-footage and --local-only on every cut command, no judge asset, no --post-card, nothing posted or sent. Hand the cut to Video Editor in a new thread, then Motion Designer, QC Judge and Gatekeeper. End with the same report: each teammate's result, every failure with its reason, and what Devin must do before anything is posted.

**Marketing Chief:**

Checking whether the earlier retry left a partial cut before I hand step 4 to Video Editor in a new thread.

> Bash

> mcp__agents__coordinate_bots

> Sent to Video Editor

**Marketing Chief:**

I've restarted the job at step 4. Video Editor has the v1 cut in a new thread, #MAUSBOT-JOB-01 rerun · Day 1 cut v1, which reports back to me when it finishes.

- **Nothing from the failed run is left.** I checked before handing it over: there's no real-footage output folder and no finished Day 1 version.
- **Story Miner's Day 1 source is unchanged and won't be assembled again.** That covers the 50.9 s video, the transcript and the loaded script.
- **The brief and the rules are the same as before.** It's the daily format with the corner day label and the existing silence before "I need help", run with `--lane real-footage --local-only`. No judge asset, no Slack card, nothing posted or sent.

Next, in order: Motion Designer checks the hook, captions and end card; QC Judge runs QC on the pack; Gatekeeper registers the approval request on this Mac with no Slack card. Each starts only after I've checked the previous step's files.

> Resumed with a question from Video Editor, reviewing
