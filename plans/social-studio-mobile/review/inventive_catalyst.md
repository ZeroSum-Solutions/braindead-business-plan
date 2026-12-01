# Review: Inventive Catalyst (Goldfish)

Reviewer: Inventive Catalyst persona (`/Users/zero-suminc./projects/tools/third-party/elephant-goldfish-model/agents/inventive_catalyst.md`), REVIEW mode, fresh context.
Document: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/PLAN.md` (2026-11-28).
Also read: `SCOPE.md`, `concepts_brief.md`, `research/01-videos.md` (ranked list), `research/02-channels.md` (merged findings), `research/04-local-inventory.md`, `research/05-growth-and-hooks.md` (videos 1 and 2).

Labels: **checked** = I read the file or ran a read-only command on 2026-11-28. **inferred** = my judgment. Numbers on example cards are examples, not results.

## 1. False compromises found

The plan is balanced on transport, edit model and agents. I found no false compromise there. The learning loop accepts three trade-offs as if they were laws:

| # | Severity | Accepted trade-off | Where | Why it is not a law |
|---|---|---|---|---|
| F1 | Major | **Real signal against fast signal.** A rule needs "three of the last four videos" (9.1), and the proof needs 14 days (9.3). One approved cut gives one label per video. | 9.1, 9.3 | One video can give several real labels, and a rule can be tested on old videos the same day. |
| F2 | Major | **No posts means fake audience numbers.** Rank 4 is a seeded generator that "teaches nothing true" and exists "so the measure and lift code, charts and tests run". | 9, 8.6 | Real numbers exist: other creators' real upload histories, and Devin's own attention as a viewer. |
| F3 | Major | **The proof is "thumb edits per video goes down".** | 9.3 | This number also goes down when Devin gets tired, films simpler scripts, or stops fixing things. The plan says it "cannot be faked", but it can fall for reasons that are not learning. A fixed archive, scored on videos the rule did not come from, removes most of that confound. |
| F4 | Nit | Tier-1 changes apply after a count (three matching diffs) and a clamp. | 9.2 | The count is a proxy for "this rule helps". A direct held-out test is cheap (idea 1). |

## 2. Ideas, ranked

**Ranking rule:** first, how much more real the learning loop gets with no real posts; then cost. All six avoid real posting, real people and new paid vendors. None adds a model call to the draft path. None needs a phone transcript (the v1 decision in section 3 stands).

### 1. Retro-cut: test every learned rule on held-out videos from Devin's own archive (Major)

- **What.** Before a tier-1 change applies, the bridge replays the draft cut of past projects with the rule on and off, scoring only projects the rule was **not** derived from (leave-one-out: derive the rule from all videos but one, score it on that one, repeat). It reports how many of Devin's held-out thumb edits the rule would have made for him, and how often it overshoots his approved cut (for example, a tighter opening than the one he kept).
- **False compromise resolved.** F1, F3, F4. Pattern: **Preliminary Action** (pre-compute the counterfactual on stored inputs) plus **Self-Service** (the rule gates itself on its own held-out score instead of on a count).
- **Why it fits phone and agent.** The Analyst does the work on the Mac on approve. The phone shows one card with one number and a per-video list. The proof of learning becomes "on footage the rule never saw, it makes N of your edits for you". That does not depend on Devin's mood that day.
- **Limit of the measure.** `ops.jsonl` records only the edits Devin made on cuts he saw. It cannot say what he would edit on a cut he never saw. So "harm" is defined narrowly as overshoot past the approved value, not as "new edits".
- **Builds on.** `ops.jsonl` (6.2), the deterministic draft path (7, no model call), tier-1 cut defaults (9.2), and `bin/engine cut replay`. **Checked:** `03-pipelines/cut/run.py` `replay(day, version, *, root)` rebuilds an EDL from the stored `inputs.json` with `model_calls: 0`, applying the overrides stored there (picks, restores, decisions, tight lines, cuts). **Checked:** `build_edl` in `edl.py` already takes `max_pause`, `end_tail`, `tight_lines`, `zoom_alternate` and `join_pauses` as keyword arguments, so rules on those can be replayed with no engine change. `PRE_ROLL`, `LINE_PAD` and `KEEP_PAD` are module constants and are not arguments: a pre-roll or padding rule needs three new keyword arguments in the engine worktree.
- **Cheapest demo.** Arithmetic only, no re-render: for a `max_pause` or opening-trim rule, compare the rule's value with each held-out project's approved value in `ops.jsonl`. Example card: "Max pause 0.26 s. Tested on 5 videos it did not learn from: it makes 4 of your 6 pause trims and overshoots once. Applied. Revert." Tap opens the per-video list.
- **Cost: S** for the arithmetic version (about half a day). **M** for the version that re-runs `build_edl` per project.
- **Secondary liabilities.** The archive starts almost empty. **Checked:** only five `inputs.json` files exist, all for day01 (`07-outputs/real-footage/day01/v1,v2`, `07-outputs/acceptance-01/day01/v1-v3`). Leave-one-out needs about five Social Studio projects before it says anything; until then the card says "not enough videos" and the plan's count rule stays in charge. Show N on every card. `replay()` re-ingests audio (whisper, seconds per project), so the full version costs Mac time per rule. It respects the 30-post rule: cut defaults are tier 1, not writing rules.

### 2. Taste duels: two cuts, one swipe (Major)

- **What.** After the draft lands, Producer offers up to three duel cards. Each card plays two versions of the same take that differ in one variable (tight or normal pauses, hook of 4 or 7 words, take 1 or take 2 of a line), and Devin swipes to the one he prefers.
- **False compromise resolved.** F1. Pattern: **Segmentation** (split one "approved cut" label into several one-variable labels). A simple per-setting pairwise score (Bradley-Terry or Elo) converges in days, not weeks.
- **Why it fits phone and agent.** A swipe is the native phone gesture. The phone already builds the cut with `AVMutableComposition` from the local file (5.3), so a variant is a second timeline over the same clip: no upload, no master render. Which variable to test next is chosen by code (the setting with the widest score interval), not by a model, so the draft path stays model-free. Producer only presents the cards.
- **Builds on.** `timeline-v1` (6.1), the local preview (5.3), tier-1 cut defaults (9.2), the hook builder's three variants (13.3). It also strengthens the judge test (risk 6): a judge family must agree with Devin's duels before it turns on. Duels give a calibration set that grows every day, instead of six videos from `picks.json`.
- **How it differs from the plan.** The v2 A/B test and the cover variants compare outcomes with an audience and need metrics. A duel compares two cuts with Devin as the judge, today, with no metrics.
- **Cheapest demo.** One duel type only: `max_pause` (an existing `build_edl` argument, so no engine change). Two duels on two videos, and the example Learn card reads "You picked the tighter pauses 4 of 4. Max pause is now 0.26 s."
- **Cost: S to M** (about 1.5 days: bridge returns two timelines, phone duel card, a score table).
- **Secondary liabilities.** Fatigue: cap at three a video and make it skippable. Side bias: randomize left and right. A duel and a thumb edit can disagree; the thumb edit wins, and the disagreement is logged. One variable per duel, or the label cannot be read. Duels on padding need the same three new `build_edl` arguments as idea 1.

### 3. Cold-eye feed: Devin is the audience (Major)

- **What.** The sandbox feed mixes Devin's "posted" videos with real shorts from the watchlist creators, both their outliers and their ordinary uploads, and it serves his own video at least 24 hours after he approved it. The app logs, with no tap needed, the second at which he swipes away from each video and whether he watched to the end.
- **False compromise resolved.** F2. Pattern: **Inversion** (the creator becomes the viewer). His swipe-away times on the reference shorts can be checked against their real outlier ratios. If he stays longer on the 10x videos than on the median ones, his attention predicts the market. If not, that gap is a finding.
- **Why it fits phone and agent.** A vertical swipe feed is the phone's own format, and the plan already builds one (8.5 Feed). The Analyst turns swipe times into a real hold curve for his own videos, which replaces the seeded hold rate.
- **Builds on.** Feed and demo clock (8.5), the watchlist refresh (8.2), `yt-dlp`. **Checked:** `data/outliers.jsonl` has 136 rows with `views`, `baseline_views` and `outlier_score`, but **only outliers**. A calibration needs ordinary uploads from the same creators too, which is the same fetch as idea 4.
- **How it differs from the plan.** The plan's Feed rating (LOVE, LIKE, SKIP, rank 3 in 9) is one deliberate tap per video. This is passive, per second, and benchmarked against videos whose real numbers are known.
- **Cheapest demo.** Five outlier shorts, five median shorts from the same creators, and two of Devin's videos in the feed. Example card: "You left your own video at 4.1 s. You stay past 8 s on the outliers and leave the median ones at 3 s."
- **Cost: M** (about 2 days on top of the idea 4 fetch: download and proxy the shorts, interleave, log dwell, one chart).
- **Secondary liabilities.** N is one viewer. He made the video, so he is biased; the 24-hour delay reduces that and does not remove it. Say so on the card. Dwell is noisy (he puts the phone down): drop views where the app went to the background. Downloading reference videos breaks platform terms; the scope allows it for study, so list it in `THIRD_PARTY.md`. Phone storage: keep 480p proxies only.

### 4. Borrowed histories: test the loop's rule-finding on real channels (Major)

- **What.** The bridge pulls the recent upload lists of the watchlist creators (title, date, views), finds rules on the older half of each channel ("hook format X beats this channel's median"), and scores those rules on the newer half. The Learn tab shows how often the loop's rules were right on real posts, against a coin flip.
- **False compromise resolved.** F2, partly. Pattern: **Intermediary** (other creators' real histories stand in for Devin's missing ones). What it exercises is the ratio against a trailing median and the rule-finding step, on true numbers. It does **not** exercise the windowed measure code (24 h, 48 h, 7 d): a listing is one snapshot, and `lift.py` wants a metric at a fixed age. The engine's 24 rehearsal posts keep covering that code.
- **Why it fits phone and agent.** The Analyst can show its own track record before it touches Devin's plan. On the phone it is one card, for example "Hook-format rule, tested on 9 real channels: right 64% of the time (coin flip 50%)".
- **Builds on.** The ratio logic in `03-pipelines/learn/lift.py` (median of trailing 10, at least 3 comparables) and the outlier logic in `03-pipelines/intel`, `hook_format` (13.3), the watchlist refresh (8.2).
- **Cheapest demo.** Nine channels from `research/02-channels.md` (37 to 40 uploads each), one rule type (hook format, read from the title), one card.
- **Cost: M** (about 2 days). It needs a fresh free fetch: **checked**, `data/outliers.jsonl` holds only the 136 outliers, and the research listings were not saved as data on disk. The research says `yt-dlp --flat-playlist` worked for all nine channels and carried an upload date (`02-channels.md` C.3, **not re-checked**); if a listing lacks dates, split by playlist order. It adds one batch model call per title to classify the hook format (Jev or Sonnet), off the draft path.
- **Secondary liabilities.** These are other people's channels: the test checks the method, not Devin's taste. A title is not always the spoken hook. Flat listings round view counts to about three figures. Recent uploads have unfinished view curves; drop the newest week. For Devin it may set tier-1 hook-class weights (already allowed from public numbers in 9.2) and changes no writing rule, so the 30-post rule holds.

### 5. Predict-then-grade ledger for Producer (Nit, cheap)

- **What.** Every agent batch carries one falsifiable prediction with a probability (example: "you will keep this batch, 0.7"). The bridge grades it against the real signal when it arrives and shows a calibration score per role on the Learn tab.
- **False compromise resolved.** F3. Pattern: **Blessing in Disguise** (a wrong prediction becomes a training case) and **Self-Service** (each role reports its own accuracy). "The app learned" becomes "Producer's guesses got better", which is visible and hard to fake.
- **Why it fits phone and agent.** It is the agent being honest about itself, in one line on cards the plan already shows. It follows the plan's rule that a judge returns a probability and code applies the threshold (13.2).
- **Builds on.** `batch_id` and keep or undo (6.2), Jev probabilities (13.2), the per-post scoreboard (13.2). In v1 it grades on keep or undo; ideas 2 and 3 add more signals when they exist.
- **Cheapest demo.** Predictions on agent batches only, graded by keep or undo. One example number on Learn: "Producer's keep predictions: Brier 0.18 this week, 0.26 last week."
- **Cost: S** (about half a day: one field in the batch, one grader, one number).
- **Secondary liabilities.** An agent can game it by predicting only safe things: score against a base rate, not raw accuracy. It adds output tokens to each agent turn, not a new call. It needs about 20 graded predictions before the number means anything; show N.

### 6. Day-0 pace prior from `picks.json` (Nit, cheap)

- **What.** Before the first video, the Analyst compares the pacing of the reference videos Devin rated LOVE with the ones he rated SKIP and uses the difference to preselect the pace toggle (tight, normal, loose, 13.1). The first cut starts nearer his taste, and the thumb-diff loop starts from a prior instead of from engine defaults.
- **False compromise resolved.** F1 (cold start). Pattern: **Preliminary Action**.
- **Why it fits phone and agent.** Day 1 is the demo that matters most, and the first draft can carry the chip "Pace seeded from your picks".
- **Builds on.** **Checked:** `00-research/reference-videos/picks.json` holds 91 ratings, and all 91 carry measured pacing (`m`: `shots`, `med_shot`, `cpm` cuts per minute, `first_cut`, `longest`). Note: `first_cut` is the time of the first shot change, not the lead-in before speech, so it does not map to `pre_roll`. The usable field is `cpm` (or `med_shot`), and the mapping to the pace toggle is **inferred**.
- **Cheapest demo.** Median `cpm` for LOVE against SKIP. If LOVE is clearly faster, preselect "tight". One chip on the first draft.
- **Cost: S** (a few hours).
- **Secondary liabilities.** The references are other people's edits, many with B-roll. Devin's v1 is one talking-head track, so their cut rate is not reachable; only the direction (faster or slower) transfers. **Checked:** `picks.json` has no view counts, so it gives taste only, not taste against the market (idea 3 covers that). It is a one-off: its value ends once thumb diffs and duels take over.

### Considered and cut

- Live retake coach on the phone (flag a dropped "not" while filming). It needs a phone transcript, which the plan rejected with a measured reason. v2 at most.
- Reason chips on every thumb edit. Too much friction. A single "why?" chip only when Devin undoes a whole agent batch is a cheap add to idea 5, not its own idea.
- Overnight self-play (the Mac tries rule variants on the archive at night). It is the automated form of idea 1; build it after idea 1 has an archive.

## 3. What to drop to pay for ideas 1 and 2

Ideas 1 (S) and 2 (S to M) cost about 2 days. These three drops pay for that. The table says what does each dropped job **with only ideas 1 and 2 built**; ideas 3 and 4 are extra and are not assumed.

| Drop | Where | What the plan says it is for | What does that job instead (ideas 1 and 2 only) | Saves (inferred) |
|---|---|---|---|---|
| The seeded simulated-metrics generator and its SIMULATED charts and fields (views, hold rate, shares, saves, lift on fake numbers) | 8.6 v1 row 3, 9 rank 4, 13 phase 4 row | "So the measure and lift code, charts and tests run" | Tests: the engine's 24 rehearsal posts in `data/_rehearsal/` already run the measure and lift code. Learn tab: thumb edits per video, share of the first cut kept (both already in 8.6), the LOVE, LIKE or SKIP rating, duel results and held-out rule scores. The demo clock still moves a post to "posted" and asks for the rating. Every number shown is real, so no SIMULATED badge is needed. | About 1 day |
| Per-platform caption editing with limit checks, and the "change one character, the approval voids" step | 8.5 Queue, phase 4 demo | Show the byte-bound approval as a feature | Keep one hold to approve (the engine gate already exists). The phase 4 demo becomes: hold to approve, schedule, tap +24 h, watch the video land in the Feed, rate it. Nothing is posted, so per-platform limits protect nothing. | About 0.5 to 1 day |
| The Discover stat chips: spike or steady, comments per view, the per-format baseline recompute | 13.2, phase 3 row | Dashboard depth on Discover | The engine's outlier score and tier already sit on each card. Keep the outlier card, the hook-class filter and "Turn into today's script". | About 1 day |

The phase 3 v1 list in section 13 is long (12 items). That list is where the plan drifts toward "a dashboard". The drops take the parts that do not feed the loop.

If ideas 3 and 4 are funded later, they replace the dropped simulated hold rate with a real one (idea 3) and give the Analyst a track record on real posts (idea 4).

## 4. Ideal final result (IFR)

The loop learns from Devin with no audience, proves each lesson on footage it did not learn from, and tells him how often its own guesses were right. Every number on the Learn tab is real, so no number needs a SIMULATED badge.

## 5. Conflicts with plan decisions

- The draft path stays model-free in all six ideas. Idea 2's next-variable choice is code. Idea 4 adds one batch model call (hook-format classification), off the draft path.
- No idea needs a phone transcript.
- The 30-post rule holds: ideas 1, 2 and 6 change only tier-1 cut defaults or the preselected pace, and idea 4 changes only tier-1 hook-class weights. No idea changes a writing rule.
- `max_pause` rules and duels work with today's `build_edl`. Pre-roll and padding rules need three new keyword arguments in the engine worktree (not the live engine).
- Ideas 3 and 4 share one free `yt-dlp` fetch of full upload lists. Idea 3 also downloads reference shorts for local study; the scope allows it. Add both to `THIRD_PARTY.md`.
