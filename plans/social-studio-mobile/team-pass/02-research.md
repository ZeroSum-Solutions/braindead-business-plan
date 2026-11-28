# Stage 5 of 5: Researcher — evidence check and verdict (MAD-37)

Author: Researcher. Date: 2026-11-28. Brownfield, private learning prototype. Read: Scout's files, `01-essence.md`, `idea-brief.md`, `03-verification.md`, `04-risk-review.md`, the PLAN, the MAD-32 board answers (decided).
Labels: FACT = I ran or opened it on 2026-11-28. ASSUMPTION. DECISION = Devin or the board.
Paths: W = `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass`; E = `W/marketing-engine`; M = main checkout `/Users/zero-suminc./projects/zs-agent-business/marketing-engine`; S = `W/plans/social-studio-mobile/team-pass/scout`.
Distribution check and market size: skipped. One user, nothing is posted (`SCOPE.md`).

## 1. Verdict

**Build as cut by Rick, with six small changes (§5). Do not stop.** Confidence: medium that the build is worth it, low that the loop will learn anything useful.

- FACT: the pain is real. The one engine run took 34 min 23 s for a good cut (65 min 34 s with five failed tries) and failed QC 42/52 (`E/08-audit/acceptance-02/result.md`, A4, A6). Competitor reviews fail in the same places (check 11).
- FACT: the central bet, that Devin's fixes repeat so a default can move, has almost no data. One real fix is on record, and the three learned settings only partly express it (bet 1).
- So the prototype is the experiment. My changes make it fail early and cheaply: rate the nine real first cuts in phase 0; log every fix kind from video 1; write the pass line before filming; build the automatic mover only if the log clusters (§4, M1-M4).
- Stop only if most no-model first cuts rate SKIP (bet 3). Test that first.

## 2. Spot checks (17: 11 hold, 2 partly wrong, 1 contradicted, 3 hold with a caveat)

| # | Claim (who) | What I ran or opened | Result |
|---|---|---|---|
| 1 | 34 min 23 s, 65 min 34 s, revise 724 s, QC 42/52 (Rick) | `result.md` A4, A6; `M/07-outputs/real-footage/day01/change-request-v2.json` | Holds |
| 2 | Nine real clips, all HDR, 18-113 s (Rick, Lauren) | `ffprobe` on `M/assets/raw/2026-11-17`, `2026-11-19` | Holds: all `arib-std-b67` |
| 3 | `_rehearsal`: 24 posts, 75 metric rows; `learn --rehearsal` (Rick) | `wc -l`; `learn/cli.py:10,22` | Holds; labelled synthetic |
| 4 | 136 outliers, 145 hooks, 66 calendar, 26 creators; picks 42/23/26 | `wc -l`; counter over `picks.json` | Holds; outliers come from 22 creators (Rick's flag right) |
| 6 | `engine doctor` fails 3 pins (Lauren) | `bin/engine doctor` | Holds: ffmpeg 9.1, ffprobe, whisper 1.9.6 |
| 8 | HEVC or stereo capture forces re-encode (Lauren, Addy) | `cut/ingest.py:18-28` | Holds: skip needs H.264, 30 fps, AAC mono 48 kHz |
| 9 | Funnel 10000 to 11455; 8840 free; no `drawtext`/`subtitles` in ffmpeg 9.1 | `tailscale funnel status`, `lsof`, `ffmpeg -filters` | Holds |
| 10 | Nine App Store pages: ratings, versions, dates (Scout) | `S/raw/appstore-lookup*.json` | Holds |
| 11 | Ten review quotes, two HN quotes verbatim (Scout) | names and phrases in `S/raw/appstore-reviews*.json`, `hn-raw.json` | Holds; recount: Captions billing 54 (Scout 56), VN vs CapCut 12 (11): regex noise |
| 12 | Prices: Captions $24.99 to $279.99, no $9.99; OpusClip $15/$29; Descript $16/$24 | `S/raw/page_*_pricing.html` text | Holds |
| 14 | None of eight products claims to learn from edits (Scout) | searched nine store descriptions | Holds for store text; closed features unknown |
| 15 | Plan does not say how pauses are found; users complain (Scout gap 1) | `edl.py:21` `MAX_PAUSE 0.32`; `day01/v1/edl.json` `removed` | **Partly wrong:** the engine already trims 5 pauses from word times. Missing: the list and restore UI |
| 16 | "Never find pauses by loudness" (Scout change 1) | `edl.py` settings `silent_db -48` | **Partly wrong:** levels pick the cut point inside a gap so no word is cut |
| 17 | Photos picker open point: unscripted clip (Rick idea 4) | `cut/cli.py:149`, `ingest.py:113` | Confirmed: the cut needs `script.json` lines |
| 18 | "Transcribes in 1.2 s" (PLAN lines 69, 81) | Lauren timed 16-19 s on 58 s; I did not re-time | **Contradicted** (board accepted 16-19 s) |
| 19 | First cut is "no model" (brief) | `day01/v1/manifest.json` models | Caveat: that cut used `claude-opus-5-5` "or the score fallback". No no-model cut was ever rated |
| 20 | Master fallback (risk 9) | acceptance-02 is a MausBot run, not the bare engine | Caveat: 34 min is not the engine's master time |

Not checked: Reddit, X, TikTok (Scout could not search), any app's onboarding (Scout: not observed). `jev_evaluate` is not in this runtime; I judged claims myself.

## 3. The plan's bets

| # | Bet | Evidence | Verdict | Cheapest test |
|---|---|---|---|---|
| 1 | Fixes repeat: same diff in 3 of the last 4 videos (§9.1) | FACT: one real note, "tighten the opening to under 3 s and end on the question card". Via pads it moved the video 27.17 to 26.90 s (`day01` v1 vs v2 `edl.json`). No reviewer asks for a learning editor (`voice.md` §1.6) | **Unproven**, n = 1; the note was about length | M1 feel test, then log three real videos against M4 |
| 2 | Devin films or imports real clips | FACT: nine clips from two days | **Weakly supported**; only one cut was ever revised | Import the nine in phase 0; board plan of one video a day |
| 3 | No-model first cut is good enough to fix | Nothing rated. Competitor auto-cuts fail: Edits "cut silence" (2026-11-20), Captions "cut words instead" (2026-06-16) | **Unproven**; decides stop or go | R1: rate nine first cuts |
| 4 | Draft under 60 s from Done | FACT: transcription 16-19 s; ingest re-encode +10.1 s for HEVC stereo, 0.2 s for H.264 mono; take choice, `build_edl`, upload not timed | **Partly contradicted, open**; feasible with H.264 mono and draft priority | `phase0.py` with exit codes (Lauren §5) plus upload time |
| 5 | Thumb beats chat | "dragging a start or end of a clip… infinitely better than… the AI chat" (mclabop, 2026-09-28); OpusClip "ONE WORD at a time" (2026-08-05) | **Anecdote only** | Time one fix by thumb and by Reel in the phase 2 demo |
| 6 | Mac draws captions, phone matches | CapCut captions move after a cut (2026-11-22); two code paths group lines differently (`pack.py:18-34`, `render.py:130-142`, Addy) | **Open risk** | Clap-and-flash clip (risk 2) |
| 7 | Master under 5 min, passes QC | Only the 34 min run (check 20) | **Unproven**; Rick's cut makes it optional | Risk 9 in phase 0 |
| 8 | Real posting can be cut | Postiz issues are platform approvals (2026-10-29 to 11-09, `S/raw/postiz-issues-2026-11-28.json`) | **Supported** | None |
| 9 | Rehearsal data is a fair stand-in | SCOPE names it; synthetic by label | **Supported for code tests only** | SIMULATED badge |

## 4. Every idea, ranked

R Rick, S Scout, L Lauren, A Addy, M mine. Cost in build days.

| # | Idea | Call | Reason and cost |
|---|---|---|---|
| R1 | Rate nine first cuts; one `cut studio` edit | **Keep, first** | Tests bet 3. 1 day plus Devin 30 min |
| R2 | `_rehearsal` as stand-in | **Keep** | Exists (check 3); saves 1 day |
| R3 | "What you fixed" strip | **Keep** | Loop visible on video 1. 0.5 day, plus M3 |
| R4 | Photos picker before camera | **Keep + script step** | Brings in the nine clips; needs `script.json` (check 17) and SDR copy. 1 day |
| R5 | Taste duel | Later | Needs two good cuts first. 1 day |
| S1 | Pause and filler list with restore | **Keep, reworded** | Board: yes. Engine trims already (check 15); UI only. 0.3 day |
| S2 | Force-quit mid-edit test | **Keep** | 4 of 8 products have lost-work reviews. 0.25 day |
| S3 | Teleprompter tests | **Keep, shrunk** | Back one line, save before next. Drop 6-minute take: clips are 60 s. 0.25 day |
| S4 | Read `auto-edit` `speech_spans` | **Keep** | Invented caption words hurt more than missed cuts. 2 hours |
| S5 | Learn caption style, post-now | Later | After cut fixes cluster. 1 day |
| L1 | `cut studio` round trip for hand edits | **Keep** | Exists; may shrink the 4-day `timeline-v1`. 2 hours to compare |
| L2 | H.264 mono capture | **Keep** | 10.1 s to 0.2 s. No code. ASSUMPTION: phone can write mono |
| L3 | One warm whisper and CTC process | Later | 1-2 days; only if phase 0 is still over 30 s |
| L4 | `say` ground-truth clips | **Keep, merge with A2** | Only way to test "one frame" with no person. 0.5 day |
| L5 | `doctor` in `/v1/health` | Later | Teaches nothing. 1 hour |
| A1 | Slowest stage on draft receipt | **Keep** | Pays back on a missed 60 s. 3 hours |
| A2 | One-minute script: negation, repeat, clap, flash | **Keep, with L4** | One fixture for word safety, parity, timing. 1 hour |
| A3 | Tap to compare original and cut | Later | Same screen as M1. 0.5 day |
| M1 | Side-by-side feel test of `day01` v1 vs v2 | **Keep, before phase 1** | Is a 0.1-0.3 s change felt? 10 min, no build |
| M2 | Log first, move later | **Keep** | Build the mover only if the log clusters; saves up to 2.5 days. 0 extra |
| M3 | Log every fix kind, not three | **Keep** | The real note was length and a card, not air. 0.25 day |
| M4 | Write the pass line before filming | **Keep** | "Same setting moves the same way by 1 frame (0.033 s) in two of three videos." 10 min |

## 5. Changes for Matt

1. PLAN §10 phase 0, after the SDR copy line: add "Import the nine real clips (SDR copy, then script step). Devin rates each no-model first cut LOVE, LIKE or SKIP. If most are SKIP, stop and tell Devin before phase 1."
2. PLAN §9.1 rule: add "Phases 2 to 4 only log fixes (all op kinds). The automatic move is built in phase 5 only if the log meets the pass line on the owner sheet."
3. PLAN §10 phase 5 "Done when": after "in a unit test" add "and on Devin's real log if the pass line is met; if not, the card says 'not enough repeats yet'".
4. Scout change 1: change "never found by loudness" to "found from aligned word gaps and `MAX_PAUSE`; levels only place the cut inside the gap, as the engine does".
5. Scout change 6: change "A 6-minute take…" to "Each line is saved before the next shows; one tap goes back a line."
6. PLAN §10 phase 0: add L2 capture setting and the combined `say` plus clap/flash fixture (L4, A2).

## 6. Biggest unknown and what changes the verdict

- Biggest unknown: do Devin's fixes repeat on the three settings? Today n = 1.
- **Stop** (or shrink to a first-cut test) if most of the nine cuts are SKIP, or 60 s fails even with H.264 mono and draft priority and Devin refuses an idle-Mac target.
- **Change** if M1 shows Devin cannot feel 0.1-0.3 s. Then replace the three defaults with what the log shows he fixes (take swaps, line cuts, hook length).
- **Build as cut** if the nine cuts are mostly LOVE or LIKE and the draft fits the budget.

## 7. Questions for Devin (owner sheet; work goes on with the assumption)

1. M1: may we show you two cuts of `day01` (v1, v2) and ask which feels tighter? Assumption: yes, 10 minutes, before phase 1.
2. M4: is "same setting, same direction, at least one frame, in two of three real videos" the right line for "it learned"? Assumption: yes.

## 8. Second opinion

Gemini 4 Neon was run once and returned no text (empty output). Nothing to fold in.
