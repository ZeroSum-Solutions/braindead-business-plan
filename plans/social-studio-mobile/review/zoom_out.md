# Zoom-out review: Social Studio mobile PLAN.md

Reviewer: Zoom Out Goldfish (Skeptical Architect), fresh context, 2026-11-28.
Read: `SCOPE.md`, `concepts_brief.md`, `PLAN.md`, `../ape-ship-mobile/PLAN.md`, `../ape-ship-mobile/DESIGN.md` (bottom bar parts),
`research/04-local-inventory.md` (parts), `marketing-engine/08-audit/acceptance-02/result.md`, `marketing-engine/03-pipelines/cut/{edl,recipes,studio}.py`,
`marketing-engine/03-pipelines/intel/cli.py`, `marketing-engine/09-mausbot/WORKFLOW.md` and `approval/README.md`.
Out of scope by instruction: licences, App Store, real posting.

Context sufficiency: passes. The objective, the user, the eight-step loop and the stand-in rules are clear.

Summary: 1 BLOCK, 13 WARN, 6 NIT. The plan's weakest point is the one Devin named last: "those analytics should help self
improve the system". The plan names no path from any post number to a change in scripts, hooks or cuts. Section 13 marks
26 rows "v1" without folding them into the build phases. And the plan puts a second bar on the screen, which goes against
Devin's approved APE SHIP design.

---

## BLOCK

### B1. The analytics never change anything in v1
- **Section:** §9, §9.2, §9.3, §1 "Done means", §10 phase 5 demo, §13.3 ("under 30 posts ... changes no writing rule").
- **Reason:** Devin's ask joins analytics and learning: "track analytics. Those analytics should help self improve the system."
  The plan swaps in an easier neighbour: "learn my edit taste".
  - §9.2 names a trigger only for cut defaults ("after three matching diffs"). "Hook-class weights ... Applied, logged" names no signal.
  - Rank 4 (simulated metrics) "teaches nothing" by design.
  - §13.3 freezes writing rules below 30 posts.
  - The proof (§9.3), the Done line (§1) and the phase 5 demo all measure thumb edits only.
  So the plan names no path from step 7 (Measure) to step 8 (Learn). The Learn tab's post numbers are only on display. §9
  says the simulated generator exists "so the measure and lift code, charts and tests run". SCOPE only asks the plan to name
  a stand-in. It does that, but nothing reads the stand-in.
- **Smallest change:**
  1. Add a "Signal" column to §9.2:
     - cut defaults come from thumb diffs (rank 1);
     - hook-class and `hook_format` weights come from public creator numbers per class (rank 2) and Devin's LOVE/LIKE/SKIP ratings (rank 3);
     - default recipe per pillar comes from ratings.
  2. Add one step to the phase 5 demo in which a number changes a script. Example: Discover shows contrarian hooks at 4x the
     creator median, and Director's next 7-day plan weights contrarian up, with a chip that cites the numbers.
  3. Optional, not needed for the fix: give the simulated generator a planted audience preference (for example "hooks of
     5 words or fewer get 1.5x hold"). Then the existing `lift.py` and `experiments.py` are tested on whether they recover
     the planted rule. The test stays badged SIMULATED.

---

## WARN

### W1. Step 6 (schedule) waits on the slow, unreliable master path
- **Section:** §8.5 (hold to approve "bound to the exact bytes of the video"), §5.3 ("minutes"), §4, §11.
- **Reason:** The approval binds the video bytes, so a post can be scheduled only after the master exists. The master is
  the full engine path. In `08-audit/acceptance-02/result.md`, the good v1 run took 34 min 23 s, after five failed attempts
  (65 min 34 s to a first cut). The revise took 724 s against a 600 s limit, and QC failed (42 of 52 checks). §5.3 says
  "minutes" and §11 has no risk row for it. That run was a MausBot job, not the bridge, but it used the same engine path.
  At the measured 12 to 34 minutes per render, with failed attempts on top, Devin may not film and schedule in one sitting,
  and step 6 can stall.
- **Smallest change:**
  - Add a risk row: one master render of `IMG_0306.MOV` in the worktree in phase 0, recording its time and pass or fail.
  - Write the measured figure into §5.3.
  - For the simulated feed, let the approval bind the draft (timeline `rev` plus the source SHA-256) when no master exists,
    and let the Feed play the draft composition.

### W2. The tier-1 "automatic" cut knobs are not parameters in the engine
- **Section:** §9.2 tier 1, §10 phase 5 demo ("Opening tightened from 0.25 s to 0.16 s").
- **Reason:**
  - In `03-pipelines/cut/edl.py`, `PRE_ROLL = 0.25`, `LINE_PAD` and `KEEP_PAD` are module constants. The only other value
    set is a boolean `tight` that switches to `TIGHT` (0.15 / 0.06 / 0.08).
  - The recipe-to-EDL mapping in `recipes.py` (lines 242-247) passes `max_pause`, `zoom_alternate` and `join_pauses`. It
    passes no pre-roll or padding value.
  - So, from what was read, 0.16 s cannot be produced without changing engine code.
  - "Clamped to the engine's own safe ranges" names ranges this reviewer did not find. A grep of `edl.py` and
    `recipes.py` shows only the hook rule "first word by 0.4 s".
- **Smallest change:**
  - Add a phase 0 task: in the worktree, make `pre_roll`, `line_pad` and `keep_pad` parameters of `build_edl`, each with
    a named min and max. Add this to risk 4.
  - Say in §5 that this change is why the worktree exists.
  - Name the file that holds the safe ranges.
  - List the tier-1 cut knobs exactly: these three plus `max_pause` and zoom on or off.

### W3. Section 13 adds 26 v1 items and leaves §8 and §10 stale
- **Section:** §13 (delta table, §13.1 to §13.3), §8, §10.
- **Reason:**
  - The §13 tables mark 26 rows "v1". A few are rules, one is a pattern, and the thumb-diff row is already §9. About 14
    of them land in phase 3, which §10 sizes at two days. Examples: the
    hook builder, `hook_format`, the three-question check, the no-repeat check, hook-bank structures, the SEEN/INFERRED
    pill, the per-format baseline, the spike/steady chip, comments per view, the travels badge, the linter, the 3-turn
    review loop and the NEW slot.
  - "About two days" for all 26 is not believable.
  - §8 and §10 were not updated, so v1 scope now lives in two places.
  - One v1 item ("curiosity swing", §13.3) is missing from the delta table.
  - This is the YAGNI failure the brief's lens asked about. The Discover chips decorate the loop and do not close it.
- **Smallest change:**
  - Fold §13 into §8 and §10 so that one list defines v1.
  - Keep in v1 only the items that feed the loop: the brand kit, the playhead time on notes, the per-post scoreboard,
    `hook_format`, and the two data and secret rules.
  - Also keep two cheap items: the key-word box captions (the one caption style) and the code-only checks of the linter.
  - Move the rest to v2:
    - the Discover chips;
    - the hook-bank structure;
    - the curiosity swing;
    - the 3-turn review loop and the Jev three-question hook check;
    - the no-repeat check;
    - the NEW slot;
    - the two toggles and the eyes-closed and sound-off preview.
  - Then estimate the phases again.

### W4. "AI agent driven" is thin: v1 is five manual tabs plus a chat bar
- **Section:** §7, §8.1, §10, §13.1 ("Overnight preparation ... v2").
- **Reason:**
  - In v1, the agent answers notes.
  - The draft path has no model call.
  - Director's seven script cards feed Today, but only after Devin asks for a campaign.
  - Nothing is agent-initiated, and no step chains to the next. After Done, Devin walks Touch-up, Plan, Queue and Feed
    by hand.
  - The brief's "inventive" lens names exactly this result: CapCut plus a scheduler plus a dashboard.
- **Smallest change:** Wire existing parts only; add no new roles or screens:
  - (a) After Done, Producer chains draft, caption and a proposed slot into one "Ready to schedule" card on Today.
  - (b) A "Plan tomorrow" action on Today runs Scout and then Director on the current data and lands the script card.
  - Pay for it with the cuts in W3.

### W5. The Producer bar above the tab bar reverses Devin's approved design
- **Section:** §8 ("The Producer bar sits above the tab bar. The look comes from ... DESIGN.md, unchanged").
- **Reason:** `ape-ship-mobile/DESIGN.md` rules this out:
  - line 10, Devin's words: "We dont need two bars one right above the other": one bottom bar, which morphs into the agent chat;
  - lines 143-145: "Bottom bar: one pill that morphs" replaces the stacked composer and tab pill;
  - line 255: "There is one bottom bar per screen."
  §8 claims DESIGN.md unchanged and then breaks it.
- **Smallest change:** Replace the Producer bar with DESIGN.md's morphing bottom pill. Producer takes the agent slot that
  Ham holds in APE SHIP.

### W6. The relation to APE SHIP is stated but not defined
- **Section:** §2 ("Standalone app. It shares APE SHIP's design tokens and card types"), §3, §12.
- **Reason:**
  - APE SHIP's catalogue has 14 cards. Only the slot picker (7), post preview (10) and crew progress (13) overlap. The
    script card, timeline batch, trend card and proposed-change card are new, and the plan does not name them as new.
  - APE SHIP's J2 is this same loop. There the Producer is "Reel" under the Chief "Ham", and the app is a client of the
    zs-business portal API. Social Studio is a client of a new `studio-bridge`.
  - The plan does not say which modules (Film with teleprompter, Touch-up, `timeline-v1`) are meant to become APE SHIP J2
    and which are prototype only (sandbox feed, demo clock).
  - It does not note that APE SHIP's cut-list item 2 (the in-app camera and teleprompter) is the part this prototype de-risks.
  - "Producer" is also APE SHIP's role name for Reel.
- **Smallest change:** Add one table to §3 or §12: module, then "feeds APE SHIP J2" or "prototype only". List the four new
  card types as proposed additions to the APE SHIP catalogue. Rename the visible agent, or adopt Reel.

### W7. "Done means" tests five of the eight steps and contradicts the learning rule
- **Section:** §1 "Done means", §9.1 step 2.
- **Reason:**
  - The Done line covers Film, Edit, Touch up, Schedule and post, and Learn. It leaves out See, Plan (campaign) and Measure.
  - "The next day's script shows a rule the app learned from that edit" contradicts §9.1. There a change needs the same
    diff in three of the last four videos, and the phase 5 demo says "after three videos".
- **Smallest change:** Rewrite Done as one pass through all eight steps:
  - Discover leads to a script;
  - the 7-day campaign holds that script;
  - film, cut and touch up;
  - schedule and feed;
  - the scoreboard row;
  - after three videos, a learned rule appears and a number-driven weight (B1) shows on the next plan.

### W8. The proof of learning has no baseline
- **Section:** §9.3 ("thumb edits per video goes down").
- **Reason:** Fewer edits can have other causes: Devin gets tired, gets used to the tool, accepts more, or Director writes
  shorter scripts. The number then falls with no learning, so it does not show that "the app learned his taste".
- **Smallest change:** The draft cut is deterministic and takes seconds. For each new take, also run the day-1 defaults,
  and report the edits each version needs to reach Devin's final cut (frozen baseline against learned). This uses existing
  parts only.

### W9. The new edit model is not tied to the engine's own edit path
- **Section:** §6.1, §6.2, §11 risks 4 and 5.
- **Reason:**
  - The engine already has `cut where`, `cut revise --cut A-B | --pick L3=L3-t2 | --hook` and `cut studio-apply`.
  - The `studio.py` header says that every change goes back through `cut revise`, which keeps the word-safe cuts, the
    negation guard, the editor-decision rule, loudness and QC.
  - §4 lists these commands, but §6 never says whether thumb and agent ops become `revise` requests or skip them. It says
    only "an adapter".
  - Without that link, risk 5 (lost negation) exists only because there are two edit models.
- **Smallest change:**
  - Add one sentence to §6.2: op kinds map to the revise vocabulary (`cut_word` and `trim` to `--cut`, `swap_take` to
    `--pick`, `set_text` to `--hook`), and the master comes from `revise` / `studio-apply` on the replayed ops.
  - Extend risks 4 and 5 to test whether the revise checks can run on an op batch without a full render. A failure there
    is itself a finding for the plan.

### W10. "See social trends" has no trend card and no refresh
- **Section:** §8.2.
- **Reason:**
  - v1 Discover is an outlier list from a fixed 26-creator watchlist, refreshed by `yt-dlp`.
  - §8.2 counts "99 trends on disk", and §5.2 has `GET /v1/trends`. But no trend card or trend refresh is defined, so
    nothing in v1 shows what is rising now.
  - The engine already has:
    - `bin/engine intel run` (scan, score, harvest);
    - `trends`, `keywords` and `signals` rows, which `intel/runner.py` writes on every run (the keywords come from Hacker
      News, YouTube suggest and Google Trends);
    - `intel intake`, which files public video links shared from a phone. That is most of the v2 share-link feature.
- **Smallest change:** Add one "Rising" list to v1 Discover, read from the `trends` and `keywords` rows and refreshed by
  `intel run`. In §8.2 v2, note that share-link intake calls `intel intake`.

### W11. The existing agent team and the approval carrier go unmentioned
- **Section:** §3, §7, §8.5.
- **Reason:**
  - PLAN.md never mentions MausBot. The engine's existing team (`09-mausbot/WORKFLOW.md`) and its role files in
    `marketing-engine/04-agents/roles/` already cover the four roles: `intel-scout.md`, `scriptwriter.md` + `planner.md`,
    `editor.md`, `analyst.md`.
  - Both councils rejected the OpenMausBot relay for media reasons (no video upload, no resume), but the plan does not
    record that decision or reuse the role files.
  - The engine `gate` has two carriers: Slack, and `mausbot_card`, which is closed. The plan does not say whether the
    phone hold registers through `engine gate` or is a separate check in the bridge.
- **Smallest change:**
  - Add one row to §3: OpenMausBot relay rejected (no video upload or resume), MausBot team left alone.
  - Point each §7 role at its file in `04-agents/roles/`.
  - Say in §8.5 which path the hold uses: a new gate carrier, or a bridge-local check that reuses the gate's digest function.

### W12. The agent's cover, from step 4 of the loop, is gone from v1
- **Section:** §1 step 4 ("an agent makes the first cut with captions"), §8.4 v2 ("Cover frame picker"), §13.1 (cover
  variants v2).
- **Reason:** The brief's step 4 reads "the agent makes the first cut, captions and cover". In the plan, every cover row
  is v2, and §1 dropped the word. The sandbox Feed and the Queue's post preview still need a cover, so one will appear by
  accident, made by no one's rule.
- **Smallest change:** Put one v1 line in §8.4: Editor picks a cover frame without a model (for example the frame at the
  hook's end with the hook text over it, drawn by the brand kit), and Devin can change it with one tap. Keep the picker
  UI and the variants in v2.

### W13. Phase 0 runs a test that needs phase 1 code, and phase 1 is heavy for three days
- **Section:** §10 phase 0 and phase 1, §11 risk 3, §13 delta table (phase 1 row).
- **Reason:**
  - Phase 0 is "checks before code", but risk 3 kills the app halfway through an upload and reopens it. That needs the
    phase 1 app and the resumable upload endpoint, so phase 0 cannot run it.
  - Phase 1 also carries a lot for three days and a first demo:
    - the camera with teleprompter and take counter;
    - resumable 4 MB chunked upload with SHA-256 and background survival;
    - SSE with replay;
    - the bearer token by QR;
    - the draft endpoint over engine steps that risk 4 may show cannot be called apart;
    - native captions;
    - the §13 brand kit and key-word box captions.
  - The first useful thing on the phone (film, then watch a captioned cut) therefore arrives later than "days 1 to 3".
- **Smallest change:**
  - Move risk 3 to the end of phase 1.
  - Let the phase 1 demo upload with one plain `URLSession` background upload task and plain captions.
  - Put chunked resume, event replay, the brand kit and the box captions in phase 2.

---

## NIT

- **N1, §5.3 and §11 risk 2: two caption renderers.** SwiftUI and HyperFrames both draw captions, which brings the drift
  test and the DRAFT chip. A one-hour phase 0 test of the HyperFrames HTML in a transparent `WKWebView` over `AVPlayer`
  (driven by `currentTime`, with no WebCodecs needed) could remove the second renderer.
- **N2, §5.2 endpoint table and §6.1 JSON example: implementation detail in a plan.** Move them to a build spec. Keep the
  plan at components, data flow and contracts.
- **N3, §9.1 step 1 ("When Devin approves a cut"): no cut-approval event exists.** The only approval is the post hold in
  phase 4. Define a "cut final" marker in phase 2, so thumb diffs start to accrue from phase 2.
- **N4, phase 1 "Today script card": no source.** Director arrives in phase 3. Say that phase 1 reads the engine's
  existing `scripts` and calendar rows.
- **N5, §9.2 last line: overrides in two places** ("in the engine worktree and the prototype's store"). Pick one, the
  store, and pass the values at call time once W2 makes the knobs parameters. One engine commit in seven days makes drift
  a small risk, but two stores are still two sources of truth.
- **N6, §11 risk 6 and §13.1 ("calibration test in section 9").** The test is in §11, not §9. Fix the cross-reference.
