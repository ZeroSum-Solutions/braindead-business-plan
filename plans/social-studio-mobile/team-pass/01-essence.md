# Stage 1 of 5: Rick — essence, cut and ideas (gap report)

Author: Rick. Date: 2026-11-28. Mode: brownfield. Read once: `SCOPE.md`, `PLAN.md` (rev 2), `BUILD-SPEC.md`, `concepts_brief.md`, the engine files named below. Not repeated: the six reviews and the two council files.
Labels: FACT (source) = shown by a command or file I opened. ASSUMPTION. DECISION = only Devin decides.
Paths: W = `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass`. P = `W/plans/social-studio-mobile`. E = `W/marketing-engine`.

## 1. Essence

**Film once on the phone, get a captioned cut in under a minute, fix it with a thumb, and watch the app stop making the fixes you keep making.**

- ASSUMPTION: the alive part is the loop film → first cut → fix → learned default (PLAN §1 steps 3 to 5 and 8). Nothing in the engine does it today. Honest size: v1 learns three settings only (opening air, join air, zoom; PLAN §9.1). For one user that is the point of the test, not a product claim.
- Noise: the parts copied from every social tool: Discover lists, a campaign planner, a scheduler, a feed, a scoreboard of invented numbers. Each is a screen the engine already serves from the command line, or a screen that shows numbers nobody earned.
- Why this is the loop that teaches most: the only real pain on record is the cut. FACT (`E/08-audit/acceptance-02/result.md`, row A6): first cut took 65 min 34 s, five failed attempts first; the one human note, "tighten the opening to under 3 s", took 724 s on revise. That note is already the first learnable fix.

## 2. What exists (checked 2026-11-28, command next to each)

| Claim in PLAN | Result | Command or file |
|---|---|---|
| 136 outliers, 145 hooks, 66 calendar rows, 26 creators | TRUE. But the 136 outliers come from 22 creators, not 26. | `wc -l E/data/{outliers,hooks,calendar,creators}.jsonl`; `python3` count of distinct `creator_id` = 22 |
| 42 LOVE, 23 LIKE, 26 SKIP | TRUE | `Counter` over `E/00-research/reference-videos/picks.json` |
| `PRE_ROLL 0.25`, `LINE_PAD 0.12`, `KEEP_PAD 0.15` are constants; `TIGHT` set exists; `build_edl` has no pad args | TRUE | `E/03-pipelines/cut/edl.py` lines 18, 19, 20, 29, 254-257 |
| Engine refuses HDR; test clip is HDR | TRUE | `cut/ingest.py` lines 32-66; `ffprobe` IMG_0306: `arib-std-b67`, 28.84 s |
| Engine edit commands (`revise`, `replay`, `seeded`, `recipes`, `studio`, `where`) | TRUE | `cut/cli.py` |
| Funnels on 10000 and 8443; port 8840 free; ffmpeg 9.1 has no `drawtext`/`subtitles`/`ass` | TRUE | `tailscale funnel status`; `lsof -nP -iTCP:8840 -sTCP:LISTEN` (empty); `ffmpeg -filters \| grep` (empty) |
| `plant-stager-ios/ios/project.yml`; DESIGN.md line 10 and 255 | TRUE | `ls`; `sed -n '10p;255p'` |
| New repos do not exist yet | TRUE | `ls -d /Users/zero-suminc./projects/social-studio*` |

New facts the plan does not hold:

- FACT: nine real iPhone clips exist, all HDR (`arib-std-b67`): `assets/raw/2026-11-17/IMG_0284-0286`, `assets/raw/2026-11-19/IMG_0306-0311`. Lengths 18 to 113 s; two are over 110 s. Command: `ffprobe ... duration` per file. PLAN §10 phase 0 plans two clips: an SDR copy of IMG_0306 and one new 60 s clip.
- FACT: `E/data/_rehearsal/` holds 24 posts and 75 metric rows (`wc -l`). `bin/engine learn ... --rehearsal` runs on them (`learn/cli.py` line 22: "the only data before launch"). SCOPE names "rehearsal data" first as the stand-in. PLAN §9 rank 4 builds a new seeded generator instead and never names this set.
- FACT: `cut/studio.py` already gives point-and-describe edits (`cut where --at A-B`, `cut revise`, `cut studio-apply`). Devin asked for it on 2026-11-21 (file header). PLAN §6 builds `timeline-v1` beside it. The reviews noted it (`review/zoom_out.md` W9); PLAN §9 and §10 do not use it for a zero-build first test.
- FACT: `tailscale funnel status` shows a public funnel, port 10000, proxying to `127.0.0.1:11455`. AGENTS.md names 11455 as the Claude subscription proxy. I did not call it. Outside this stage; Matt and Addy should look.

## 3. Gaps, ranked

1. **The plan's learning demo can pass without Devin learning anything.** PLAN §10 phase 5 "Done when" is a unit test on `seed-diffs`. That proves the code, not that Devin's fixes cluster. Evidence: PLAN §9.1 needs 3 of the last 4 videos; the demo line says "after three videos where Devin tightened the opening". Nothing in phases 1 to 4 asks him to film real videos in that time.
2. **Phases 3 and 4 (5 days) hold nothing Devin cannot already do from the engine.** Discover, campaigns and scripts run today (`data/outliers.jsonl`, `calendar.jsonl`, 45 rows in `scripts.jsonl`). A simulated feed teaches only the rating, and the rating drives only hook weights, which are rank 2 and 3 of §9.
3. **The master render is on the critical path but not needed to learn.** PLAN §9.3 proves learning from drafts only. FACT: the only full engine run took 34 min 23 s and failed QC 42/52 (`result.md` rows A4, A6). PLAN risk 9 already holds a fallback; make it the default.
4. **No real first-cut quality measure.** The plan times the draft (risk 1) but never asks "is the no-model cut good enough to fix by thumb?". Nine real clips exist to ask it on.
5. **A new stand-in generator duplicates the rehearsal set** (see §2).
6. **Growth skills named by SCOPE are not named in PLAN.** See §5.

## 4. Fill: what to cut so Devin learns most, soonest

DECISION needed from Devin only on cut A (it moves away from his words "see trends, plan campaigns, schedule", `concepts_brief.md` §1). The rest I mark as my recommendation for Matt.

**Order, not only size.** Real filming must start at the end of phase 2, so Devin's fixes pile up while phases 3 and 4 are built. Calendar time, not build days, is the slow part of learning.

| Phase | PLAN days | Cut to | What stays | What moves to "Not now" |
|---|---|---|---|---|
| 0 | 1.5 | 1.5 | Add: run all nine clips (after SDR copy) through the local no-model path. Devin rates each first cut LOVE, LIKE or SKIP, same scale as `picks.json`. | — |
| 1 | 5 | 5 | Same size. Order changes: a Photos picker that uploads an existing clip comes first (idea 4), camera and teleprompter second. | — |
| 2 | 4 | 4 | Thumb edits, Reel proposal, undo, Looks good. Master only if phase 0 risk 9 passes. | Master tied to a revision, "older master" state, unless risk 9 passes. |
| 3 | 3 | 1.5 | Discover list from the worktree rows; "Turn into script" (one Director call); scripts and calendar read as they are. | Refresh and Rising, Scout role, `hook_format` Jev pass, hook builder and linter, campaigns, "Plan tomorrow". |
| 4 | 2 | 1 | "Post" moves a draft into a local Feed; swipe player; LOVE, LIKE, SKIP. The rating feeds only the scoreboard once hook weights are cut: drop it too if Devin wants 0.25 day back. | Schedule sheet, caption edit, approval hash demo, demo clock, "Ready to schedule" chain. |
| 5 | 3 | 2.5 | Edit-diff distiller, day-1 baseline replay, Revert, change log, Learn tab with the two charts. Runs on Devin's real videos; `seed-diffs` only for the unit test. | Simulated generator, planted preference, hook weights. |

Total 15.5 days against 18.5. A, the stub for Discover, Plan and Schedule, is the Devin call. If he refuses it, keep the PLAN's order and add only the "start filming at end of phase 2" rule.

## 5. Where PLAN.md and SCOPE.md disagree

The big rules agree (no posting, free licences, no billed API, vendors optional). Rows 1 and 2 are real mismatches. Rows 3 to 5 are silence: SCOPE permits, PLAN says nothing or chooses otherwise, which is allowed but should be written as a choice. Exact lines for Matt:

| # | SCOPE says | PLAN says | Change |
|---|---|---|---|
| 1 | Stand-in data: "rehearsal data, a judge panel or virality predictor, public numbers" (Analytics row) | §9 rank 4 builds a seeded generator; the engine's `_rehearsal` set is not named | PLAN §9 table row 4: change "A seeded generator gives each sandbox post numbers..." to "The engine's rehearsal set (`marketing-engine/data/_rehearsal`, run with `bin/engine learn --rehearsal`) is the simulated source. No new generator." |
| 2 | Growth skills: `marketing-loops`, `social`, `reverse-engineer-marketing`, `100m-leads` | §12 lists "marketingskills, treg (`rea-growth`), 100m-leads, last30days"; the three names are absent | PLAN §12 last row: change "marketingskills, treg" to "marketingskills (`marketing-loops`, `social`, `reverse-engineer-marketing`), treg". All three exist: `ls /Users/zero-suminc./projects/tools/third-party/marketingskills/skills/ \| grep`. |
| 3 | AGPL/GPL allowed: Postiz, OpenChatCut, VoiceStudio, palmier-pro | §8.5 puts "Postiz" under Cut; the other three are not named anywhere (`grep -c` on PLAN.md = 0) | PLAN §8.5 Cut row: change "Real posting. Postiz. Comment inbox." to "Real posting. Postiz (allowed by SCOPE, not needed: the local feed has no server). Comment inbox." Add to §12: "OpenChatCut, VoiceStudio, palmier-pro: not evaluated". Scout checks them in stage 2. |
| 4 | Virality predictor is a named stand-in | §9 names a judge panel (off) and no predictor | PLAN §9 rank 5: add "Virality predictor: not used in v1". |
| 5 | Byte-bound approval "may be kept as a feature to demonstrate" | §8.5 keeps it in full inside the 2 days of phase 4 | No conflict. Only a priority call: cut A moves it to Not now. |

## 6. Ideas (at most 5)

| # | Idea | Evidence | Cost | Scope |
|---|---|---|---|---|
| 1 | **Rate the first cut of the nine real clips in phase 0, and make one edit in `cut studio`.** One sheet: clip, draft time, LOVE/LIKE/SKIP, and how the point-and-describe edit felt. It is the cheapest test of "is the no-model cut good enough to fix", and of whether `timeline-v1` is worth 4 days beside `studio.py`. | Nine clips, `ffprobe` above; `picks.json` scale; `cut/studio.py` header. | About 1 day inside phase 0, Devin 30 min. | In scope now |
| 2 | **Use `data/_rehearsal` as the stand-in.** Drops the new generator and its planted preference. | 24 posts, 75 metric rows; `learn --rehearsal` runs. | Saves about 1 day. | In scope now |
| 3 | **"What you fixed" strip after Looks good.** A three-line summary: "opening −0.10 s, 2 fillers cut, take 2 on line 3". Makes the loop visible on video 1, not video 3. | Every edit is already a row in `ops.jsonl` (PLAN §6.2). | About 0.5 day, UI only. | In scope now |
| 4 | **Photos picker before camera (from the Neon pass).** Phase 1 first lets Devin pick an existing clip from Photos and upload it. The Mac converts HDR with the engine's `avconvert` path. Real fixes start at once, from clips he already has. It also tests APE SHIP's bet that the in-app camera can wait: its cut list item 2 is "In-app camera and teleprompter". | `cut/assemble.py` lines 100-122 (`sdr_copy` through `avconvert`); `cut/cli.py` line 271; `plans/ape-ship-mobile/PLAN.md` lines 398-404. | About 0.5 day, taken from phase 1's 5. Open point: how the engine cuts a clip with no filmed script, and the `avconvert` time inside the 60 s budget. Phase 0 must check both. | In scope now |
| 5 | **Taste duel.** Two cuts of one clip, one swipe. The day-1 and learned drafts already exist for the proof (PLAN §9.3). A duel gives a signal in seconds, not in days. | PLAN §14.4 calls it the best next step. | About 1 day. | Later (first add after phase 5) |

## 7. Questions for Devin (to Matt's owner sheet; work continues on the assumption shown)

1. Cut A: may Discover, Plan and Schedule be thin stubs until film → fix → learn works? Assumption: yes.
2. After phase 2, will you film one real video a day for three days with the app? Without it the learned-default demo is seeded only. Assumption: yes.
3. FYI, no answer needed: the public funnel on port 10000 points at the Claude proxy port. Is that on purpose?

## 8. Second opinion (Gemini 4 Neon, `gemini-4-neon-high`, one pass)

I checked each finding against the files.

| Neon finding | Checked | What I did |
|---|---|---|
| "Five days of phase 4" is wrong | TRUE: PLAN §10 gives phase 4 two days | Fixed in §5 row 5 |
| "Tests with one file" is wrong | TRUE: phase 0 plans two clips | Fixed in §2 |
| Rows 3 to 5 of §5 are not disagreements | TRUE: SCOPE permits, it does not require | Relabelled as silence |
| The essence overclaims: v1 learns three settings | TRUE (PLAN §9.1) | Note added in §1 |
| Feed ratings feed nothing once hook weights are cut | TRUE | §4 phase 4 row says so |
| Phase 0 should include an edit test with `studio.py` | TRUE, I had skipped it | Added to idea 1 |
| Hook builder and linter may teach more than the distiller | PARTLY: they test script style, not the film-fix loop | Kept in Not now; first to return if scripts feel wrong |
| The distiller (2.5 days) is heavy for three settings; try a manual "Save defaults" first | PLAUSIBLE, not tested | Left to Matt as a cheaper first ticket |
| Missed idea: Photos picker via the engine's HDR to SDR path | TRUE (`assemble.py`, APE SHIP cut list) | Added as idea 4 |

To stay at five ideas, the day-0 pace prior left this list. PLAN §14.4 already holds it.
