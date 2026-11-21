# MAUSBOT-JOB-01 rerun · Day 1 cut v1

**Marketing Chief:**

@Video Editor Video Editor: Job MAUSBOT-JOB-01 rerun, step 4, cut v1 of the Day 1 founder video from real phone footage. Your earlier run failed at start-up because computer control was on; it is now off. This job is shell only: bin/engine in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine. No screen, browser or app control needed.

Ready inputs (Story Miner, verified by me; do NOT assemble again): assets/raw/real-footage/day-01/ holds phone-assembled-day01.mp4 (50.9 s, SDR), assembly.json, source.json, transcript.txt and script.json (loaded, exit 0). Script: hook L1 "Oh my gosh, that was... Terrible.", lines L2-L8, ending {type: question, line: L9} "You want to direct our social media campaign?". Content limits are already applied: IMG_0310 is out, with no money claim and no lead details. Nothing exists yet under 07-outputs/real-footage.

Recipe (my call): R1 verdict-first is not selectable (`bin/engine cut recipes`), so use the default format `daily` (R0) with layers R5 day-label-spine and R6 silence-beat. Keep the existing ~1.5 s silence before "I need help" as the one silence beat and add none. No R12 loop end, because the video ends on a question. If cut run takes no layer flags, run daily and tell me how the layers get applied. In the report, say in one or two lines why daily fits and what it gives up compared with R1.

Command:
  bin/engine cut run --day 1 --lane real-footage --local-only --recipe daily
then `bin/engine cut status --day 1 --lane real-footage`.
Expected pack: 07-outputs/real-footage/day01/v1 (final-9x16.mp4, review.html, qc.json, rights.json, manifest.json).

Watch and report, without inventing words or re-staging anything:
- Honesty: takes keep their recorded order. The hook (L1, Nov 19 reaction) and the ending (L9, Nov 17 table) are not in recorded order. Report exactly what the cut did with them, or what the run said if it refused.
- Hook gate: 7 words or fewer, on screen by 0.5 s and still up at 1.5 s. The spoken hook runs about 3 s. A verbatim trim is allowed if it keeps the meaning.
- Model use: no billed api.anthropic.com or api.openai.com calls. The subscription route the engine already uses is fine. If the take-choice call would be billed, add --no-model.

Hard rules: --lane real-footage and --local-only on every cut command; never touch 07-outputs/acceptance-01; nothing leaves this Mac; no Higgsfield; no Slack, posting or contacting anyone; do not run `bin/engine judge asset`; no git push, reset or stash.

Report: each command with its exit code, the pack folder and its file list, the recipe and why, the runtime, where the hook starts and ends, any check the run flagged, and the next step.

**Video Editor:**

Running the Day 1 cut from the real footage now; a few minutes.

> Bash

> Bash

**Video Editor:**

Model route is the subscription `claude -p` with billed keys stripped, so no `--no-model` needed. Running the cut.

> Bash

> Bash

> Bash

> Bash

**Video Editor:**

The mapper gives each pause-separated chunk to only one script line. Checking how the cached transcript chunks fall.

> Bash

> Bash

> Bash

> Bash

> Bash

> Bash

**Video Editor:**

The cut stopped at take mapping; checking status and the leftover lock, then reporting.

> Bash

**Video Editor:**

I couldn't make Day 1 v1. The cut run stopped with exit 2 at the take-mapping step, before any choice, render or QC. `07-outputs/real-footage/day01/` holds only an empty `.lock` file. That is the engine's normal lock file, released and not stuck. I didn't do the rerun again, since the job allowed one rerun only.

## Commands
| Command | Exit | Output |
|---|---|---|
| `bin/engine cut run --day 1 --lane real-footage --local-only --recipe daily` | **2** | `[cut] day 01 v1: ingest` then `cut: no take found for line(s) ['L3', 'L5', 'L8', 'L9']: film them again` |
| `bin/engine cut status --day 1 --lane real-footage` | 1 | `day 01: no finished version` |

It ran for 0.36 s. Ingest worked, and the transcript came from the cache (`assets/renders/real-footage/day-01/_cache/transcript-e13468e0.json`).

## Why it failed: an engine limit, not missing footage
All four "missing" lines are in the footage, word for word. The take mapper (`03-pipelines/cut/takes.py:87`, `map_takes`) gives each transcript chunk to the one script line it matches best. Here a chunk is a whole assembled segment, not one pause-separated phrase. So one chunk that holds several script lines counts as a take of only one of them:

| Chunk (output time) | Script lines inside it | Given to | Left with no take |
|---|---|---|---|
| 0.50–8.96 s | L2, then L3 "Well, we have 58 days." | L2 | **L3** |
| 9.98–32.40 s | L4, L9 "You want to direct…" at about 18.4 s, then L5 | L4 | **L9, L5** |
| 38.50–40.82 s | L1, first half ("Oh my gosh, that was...") | L1 | – |
| 41.86–51.16 s | "Terrible." (end of L1), L7, L8 | L7 | **L8** |

The pauses between these lines are already there (0.6–1.4 s). The mapper just doesn't split a chunk at them.

## What you asked me to watch
- **Recipe:** daily (R0). `cut run` has no layer flags. In daily, the R5 day label shows by default, and R6 is a pause the cut leaves in place, not something you switch on. Daily fits because it is one take per line with tight pauses. Compared with R1 it loses the time card: the verdict "Terrible." is only a spoken, captioned hook.
- **Order of the hook (L1) and ending (L9):** the run never got that far, so nothing was refused or reordered. In this footage, L9 comes between L4 and L5, and L1 comes after L6. Putting L1 first and L9 last means moving both out of recorded order. Once the mapping is fixed, that is the next likely refusal.
- **Hook:** the spoken L1 is split across two chunks with a 1.04 s pause: 38.50–40.82 s and 41.86–42.26 s ("Terrible."), about 3.8 s in all. The hook gate wasn't reached.
- **Model use:** no model call was made. The take-choice call goes through the subscription `claude -p` route with billed keys removed, so `--no-model` wasn't needed.

## Next step (Marketing Chief decides)
Change `map_takes` so a chunk that matches several script lines is split at the pauses inside it (gaps over about 0.4 s), then do one more run. That changes engine code on Devin's branch, so I didn't make it.

> Your bot has a question — answered: answer
