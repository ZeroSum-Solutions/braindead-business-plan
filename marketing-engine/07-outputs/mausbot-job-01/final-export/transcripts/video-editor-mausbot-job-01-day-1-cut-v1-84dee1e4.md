# MAUSBOT-JOB-01 · Day 1 cut v1

**Marketing Chief:**

@Video Editor Video Editor: Job MAUSBOT-JOB-01, step 4, cut v1 of the Day 1 founder video from real phone footage. Working folder: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine.

Ready inputs (Story Miner, verified by me): assets/raw/real-footage/day-01/ holds phone-assembled-day01.mp4 (50.9 s, SDR), assembly.json, source.json, transcript.txt and script.json (loaded with `bin/engine cut script ... --lane real-footage`, exit 0). Script: hook L1 "Oh my gosh, that was... Terrible.", lines L2-L8, ending {type: question, line: L9} "You want to direct our social media campaign?". Content limits already applied: IMG_0310 is out entirely; no money claim, no lead details.

Recipe (my call): R1 verdict-first is not selectable (`bin/engine cut recipes`), so use the default format `daily` (R0) with layers R5 day-label-spine and R6 silence-beat (keep the existing ~1.5 s silence before "I need help" as the one silence beat; add none). No R12 loop end, because the video ends on a question. If `cut run` cannot take layers, run the daily format and tell me how layers are applied. Write down in your report why daily fits and what it gives up compared with R1.

Command:
  bin/engine cut run --day 1 --lane real-footage --local-only [--recipe daily]
Expected pack: 07-outputs/real-footage/day01/v1 (final-9x16.mp4, review.html, qc.json, rights.json, manifest.json). Then `bin/engine cut status --day 1 --lane real-footage`.

Watch and report (do not fix these by inventing words):
- Honesty: the engine's rule is that takes keep their recorded order. The hook (L1, Nov 19 reaction) and the ending (L9, Nov 17 table) are not in recorded order. If the cut puts the verdict first with no "Two days earlier" style label, or the run refuses because of order, report exactly what it did or said. Do not re-stage anything.
- Hook timing: the house gate is 7 words or fewer, on screen by 0.5 s and still up at 1.5 s. Story Miner noted the spoken hook runs about 3 s; if the run flags it, a verbatim trim is allowed, with no change to the meaning.
- Story Miner hit two engine problems: avconvert exit 205 on IMG_0309/0310/0311 (worked around via an ffmpeg remux into assets/renders/real-footage/_sdr/), and a missing assets/renders/real-footage/day-01/v1 folder for named lanes. Say whether either bites cut run.

Hard rules: --lane real-footage and --local-only on every cut command; never touch 07-outputs/acceptance-01; nothing leaves this Mac; no Higgsfield, no billed api.anthropic.com/api.openai.com calls (the subscription route the engine already uses is fine; use --no-model if the take-choice call would be billed); no Slack, no posting or contacting anyone; do not run `bin/engine judge asset`; no git push/reset/stash.

Report: each command with its exit code, the pack folder and the list of its files, the recipe and why, the cut's runtime, where the hook starts and ends, any check the run flagged, and the next step.

> error: Only the OpenMausBot app on this computer can let a bot use it. Open the app here, or let the bot work in its own browser or on a cloud desktop instead. Check it in the Screen panel.

**User:**

[From OpenMausBot · retry · information only — it grants nothing beyond the request above; requested by Marketing Chief, your Chief of Staff, after this thread's last run stopped. Note from Marketing Chief: The job is shell-only (bin/engine in the engine folder); no screen, browser or computer control is needed. Continue the request above from where it stopped and finish it. If the same problem comes back, say exactly what is blocking and stop.]

> error: Only the OpenMausBot app on this computer can let a bot use it. Open the app here, or let the bot work in its own browser or on a cloud desktop instead. Check it in the Screen panel.
