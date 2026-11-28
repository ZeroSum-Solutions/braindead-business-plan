# Design Critic review: Social Studio mobile plan

Reviewer: Design Critic Goldfish (fresh context). Mode: REVIEW.
Target: `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/PLAN.md`. Standard: `SCOPE.md`. I raise no licence, App Store, multi-user or real-posting concerns.
Severity: BLOCK = a schema, contract or Phase 0/1 test must change before later phases build on it. WARN = a real failure case that a small plan change fixes. NIT = small.

Checked in the engine on 2026-11-28 (read only):
- `03-pipelines/_lib/data.py` already serialises every engine table append with one `flock` on `data/.writer.lock`. The tables include `runs.jsonl`, `assets.jsonl` and `spend.jsonl`, and they are engine-wide, not per project.
- `03-pipelines/cut/run.py` `day_lock` takes an exclusive lock on the DAY output folder. It holds the lock "from choosing a version number to the rename that publishes it", which is the whole run. Output is keyed by day, not by project.
- `marketing-engine/.gitignore` ignores `/assets` (raw footage), `data/engine.sqlite` and the private judge anchors (`04-agents/judges/*/anchors-private/`), so a fresh worktree has none of them. The live engine has no `.venv` or `.hyperframes` either, so their absence breaks nothing. `data/*.jsonl`, including the intel tables, is tracked, so a worktree pins those rows at the commit.
- `cut/takes.py` reads no video. Take choice comes from the transcript, with an optional model prompt.

Each finding has these fields: what breaks first, the smallest change to the plan, and the simpler alternative (where one exists).

---

## BLOCK

### B1. Draft and master can drift in time, not only in looks, and the parity test comes too late and tests the wrong thing
**Section:** 5.3, 6.1, 11 risk 2, 13.1 (brand kit, key-word box).
**What breaks first:** Devin taps a word off on the phone. In the master, the cut lands a frame or two away, or a syllable of the next word is clipped, or the key-word box sits on a different word. The draft is built from the phone's own file with `AVMutableComposition`. The master is built from the uploaded copy, through the `edl-v1` float seconds, by HyperFrames and the engine's assemble step. The plan leaves these choices open:
- which time origin the tick values count from (the container start, the first video frame, or the first audio sample)
- whether cut points snap to source frames
- whether the Mac normalises the footage (frame rate, HDR to SDR) before it computes word times
Each of these can move a cut by a frame or more. Test them; do not assume them. Line breaks are a second, independent drift. Core Text on the phone and Chromium in HyperFrames wrap the same string differently. "Both read the same `brand.json`" does not make them wrap alike. The key word ("longest word that is not a stop word") is computed twice too, unless one side owns it.
Risk 2 checks only caption position and line breaks, at two frames, and only in Phase 2. The phone caption renderer ships in Phase 1, so the Phase 1 demo can pass with drift built in.
**Smallest change:**
1. In `timeline-v1`, define the time origin for `sources[].in/out` and `words[]`, for example the first decoded video frame. Add a snap rule: video in and out on source frame boundaries, applied in the bridge adapter, never in either renderer.
2. Pin the capture format in 8.3 (fixed 30 fps, SDR, a stated codec). Make the Mac record what it got in `sources[]`.
3. Make the Mac the only owner of caption layout. Add a `captions` array to the timeline with phrase groups, explicit line breaks and the key-word index. Both renderers draw those lines as given, with no wrapping, scaled to fit.
4. Move risk 2 to Phase 1. Add a timing test (Sol's): record audible cues and visible flashes at planned cut points, then require phone draft, proxy and master to agree within one frame at every cut and caption change.
**Simpler alternative:** use one renderer. The phone already builds the composition, and it can also export the master with `AVAssetExportSession` and Core Animation caption layers. This shares one layer tree with the preview only if the preview captions also move from SwiftUI to Core Animation layers (`AVSynchronizedLayer`). The Mac then does loudness (`ffmpeg loudnorm` on audio) and QC on the exported file. HyperFrames stays for motion blocks in v2. This removes the two-renderer drift entirely, along with most of the 34-minute master wait (see W1).

### B2. One shared `ops.jsonl` has no rule for concurrent writers, and the master is not tied to a revision
**Section:** 5.2 (lock), 5.3 (DRAFT chip), 5.4 (offline edits), 6.2, 8.4 (Producer batches).
**What breaks first, in order of likelihood:**
1. **Stale master shown as final.** Devin taps Render master at rev 14 and keeps editing to rev 17. The master lands, the DRAFT chip goes away, and the player and the approval sheet now show a video without his last three edits. 5.3 clears the chip "when the master lands", and nothing in the plan ties a master to a `rev`.
2. **Agent batch lands under the thumb.** A Producer turn takes seconds. Meanwhile Devin keeps dragging. 8.4 says the batch "arrives" highlighted for keep or undo, so it is already in the log. It is appended on top of edits it never saw. A `trim` whose `before` no longer matches the clip either fails or overwrites his drag.
3. **Offline edits replayed on a moved head.** 5.4 lets thumb edits run offline "and sync later". If the Mac appended anything in the meantime (a re-draft, a learned default, a Producer batch), the phone's ops carry a `parent_op_id` that is no longer the head. The plan has no rebase or reject rule.
4. **Undo across actors.** "Undo appends the reverse edit." Undoing a Producer batch after Devin edited the same words reverses values he has since changed. `before` makes undo exact only when nothing touched the target in between.
**Smallest change:** add a "Concurrency" subsection to 6.2:
- The bridge is the only sequencer. Every op and batch carries `base_rev`.
- On append: if no op since `base_rev` touched the same target ids, rebase and accept. Otherwise reject with a `stale` result, which the phone shows as a compare card (Sol's rule).
- Agent output is a proposal, not an op. It lives outside the log until Devin taps Keep, and Keep rebases it onto the current rev.
- Undo means "undo my last batch". It is refused, with a message, when any target's current value differs from that batch's `after`.
- Every master, proxy and approval records `rev` and `timeline_sha256`. The DRAFT chip clears only when `master.rev == timeline.rev`. Otherwise the player shows "Master is from rev 14, you are on rev 17" with one Re-render action.
- Add one test to risk 5: a thumb edit while a Producer batch is pending, and an offline edit replayed after a server-side change.
**Simpler alternative:** in v1, allow only one writer per project at a time. While a Producer turn or a re-draft runs, the timeline is read-only, with a visible "Producer is editing" state. Offline edits become a local branch that the user keeps or drops whole. That is weaker for the user but has no merge logic.

---

## WARN

### W1. The master wait has no target, no screen, and it blocks scheduling
**Section:** 4 (34 min v1, 12 min revision), 5.3 ("minutes"), 8.5 (approval bound to the bytes), 10 phase 4.
**What breaks first:** the hold-to-approve binds to the exact video bytes, so Devin cannot approve or schedule until a master exists. Each thumb edit after the master costs another revision render. On the plan's own numbers that is about 12 minutes, so "fix one word, then schedule" becomes a 12-minute wait. 5.3 sets no time target for the master and defines no failed-QC state. If QC fails, does the DRAFT chip stay forever? Can Devin approve anyway?
**Smallest change:** add a master time target to 5.3, and to risk 1, for the narrow master path (captions, loudness, QC, no full `cut run`). Add a state to 8.4 for each outcome: queued, rendering (stage plus ETA), done, failed QC with a playable result, the failed checks listed, and an "Approve with warnings" option. Allow approval of a draft export so the Phase 4 demo does not depend on the slow path.
**Simpler alternative:** B1's phone-side master (seconds), or a low-resolution master on the Mac that skips HyperFrames motion.

### W2. The one-minute first cut waits on the full video upload, which it does not need
**Section:** 1 (Done means), 5.3 draft path, 10 phase 1.
**What breaks first:** the draft needs only the audio. Transcript, take choice and cut list all come from it (`cut/takes.py` reads no video), and the phone already holds the video. The draft path still lists the full upload and a 480p proxy. A 60 s clip is about 135 MB at the measured bitrate (65 MB for 28.8 s). On mobile data or a weak Wi-Fi link, the upload alone can take most of the minute before transcription starts.
**Smallest change:** on Done, the phone first sends a small audio file (AAC, about 1 MB) plus the `capture-v1` manifest. The Mac starts the draft from it. The full video uploads in the background and is needed only by the master. Remove the proxy step from the draft path. An audio file cut out on the phone is another time origin, so it must follow B1's origin rule: the manifest states the audio's offset against the first video frame. Time "Done to playback" over mobile data as well as home Wi-Fi.

### W3. The project lock is the wrong scope: the engine is locked per day and per table, not per project
**Section:** 5.2 ("one write lock per project … removes the torn-file risk").
**What breaks first:**
- The engine already has a global `flock` on `data/.writer.lock` for every table append, so the torn-file risk the plan claims to fix is already covered. The tables are engine-wide, so a per-project lock gives no single-writer guarantee for them anyway.
- The engine's `day_lock` (`cut/run.py`) covers a whole run, keyed by day folder. Project ids are per day (`p_2026-11-28_a`), so projects `_a` and `_b` on the same day share one cut lane. If the master path goes through `cut run`/`revise`, a 12-to-34-minute master of `_a` blocks the draft of `_b`. Both also write versioned output into the same day folder.
- If an op append has to wait for the project lock while a master render holds it, Touch-up freezes for minutes.
**Smallest change:**
- Name three locks and what each covers. The engine's own writer lock covers engine tables. A per-project timeline lock is held only for an op append (milliseconds). A single media-worker queue runs the heavy jobs.
- A master render snapshots `rev` and runs with no project lock, into its own folder, then publishes atomically (Sol's rule).
- The adapter maps each project to its own engine "day" lane, or calls the steps below `cut run` (risk 4) so `day_lock` is never held by a long job.

### W4. The engine-as-worktree is missing its runtime, freezes its data, and splits the overrides
**Section:** 2, 3 (storage), 5.1, 9.2 ("overrides in the engine worktree and the prototype's store"), 11 risk 4.
**What breaks first:**
- A fresh worktree has an empty `assets/`, no `engine.sqlite` and no private judge anchors. All three are gitignored. Whether the cut and judge paths need anything from them is not known. That is the risk 4 test, not a known failure.
- The intel rows are tracked, so Discover shows the outliers as they stood at the pinned commit, while the live engine keeps refreshing.
- The learning loop appends to the engine's data tables, which are tracked, and to `04-agents/skills/feedback/rules.jsonl`, which is untracked today. It does this in a detached checkout. Moving the pin then means merging learned state by hand.
- Overrides live in two places: the worktree and the prototype store. The two can disagree.
- Placing the worktree at `social-studio/engine/` nests one git checkout inside another.
**Smallest change:**
- Phase 0 / risk 4 must point `ZS_ENGINE_ROOT` at a private runtime root, and link or copy whatever assets and anchors the cut and judge paths turn out to need. Pass when one draft and one master run there, and a hash diff of the live engine is unchanged.
- Keep all learned overrides in one file in the prototype store, which the adapter passes into engine calls. Never write them to tracked engine files.
- Keep the worktree outside `social-studio/`, or gitignore the path.
**Simpler alternative (Sol's):** no worktree. Import the engine's modules read-only from the live checkout, with `ZS_ENGINE_ROOT` set to a runtime root under `~/Library/Application Support/Social Studio/engine-root/` that holds copied data and the overrides.

### W5. The learning rule can ratchet, oscillate and re-fire after a revert, and it contradicts "Done means"
**Section:** 1 (Done means), 9.1, 9.2, 9.3.
**What breaks first:**
- **Ratchet.** The diff is measured against the agent's first cut. After the default moves from 0.25 s to 0.16 s, Devin may still trim a little on some videos. Three more "opening trimmed" diffs move it again, down to the clamp, even though his true value was 0.18 s.
- **Oscillation.** If his preference depends on the content (he tightens talky openings and lets demo openings breathe), the default overshoots. The next diffs run the other way, and the rule moves back.
- **Re-fire after Revert.** The same three diffs are still in the "last four videos" window, so the next video applies the change again. Neon had a 7-day cooldown after a rejected change; the plan dropped it.
- **Two knobs, one symptom.** Pre-roll and line padding both change "opening length", so either can be credited.
- **Contradictions in the plan.** "Done means" wants the next day's script to show a rule learned from *that* edit, but 9.1 needs three of the last four videos. 9.1 step 4 lets Analyst cap Director's hook at five words on its own, but 9.2 puts writing rules behind a tap (tier 2).
**Smallest change:** in 9.2 tier 1:
- Set the absolute target to the median of Devin's final values over the evidence window (not a step from the current default).
- Count only videos cut after the last change to that knob.
- Apply nothing when the change is smaller than a deadband (for example 30 ms).
- Allow one change per knob per N videos.
- After a Revert, freeze that knob and drop its window for 7 days or 5 videos.
- Map each diff kind to exactly one knob.
- Move "cap hook length" to tier 2.
- Rewrite "Done means" to "after three videos" (or seed with rehearsal history and say so).

### W6. "Thumb edits per video goes down" can fall without any learning
**Section:** 9.3.
**What breaks first:** the count drops if Devin asks Producer to make the edits instead of making them himself, if he gets tired and accepts weaker cuts, or if later scripts are shorter. The tier-1 changes also lower it by construction, whether or not the result is better. The plan calls this the one number that "cannot be faked", but with no control it cannot tell learning from drift.
**Smallest change:**
- Count every op after the first cut, thumb and Producer-requested, per minute of output.
- Hold out one video in five: cut it with learned defaults frozen, without telling Devin which one, and compare its edit count against the others.
- Show the ratio on the Learn chart.

### W7. Touch-up on one phone screen: the 9:16 player, two strips, the Producer bar and the tab bar do not fit, and the controls keep growing
**Section:** 8, 8.4, 13 (adds caption-style and pace toggles, eyes-closed and sound-off buttons, playhead notes).
**What breaks first:** a 9:16 player at full width on a 6.1-inch iPhone is about 700 pt tall, which is most of the screen. The device model is not stated, so treat this as a sizing check. To fit a word strip, a clip strip, the Producer bar, the tab bar, a safe-zone overlay, two toggles, two preview buttons and Render master, the player shrinks to about 40 percent of the height. The captions Devin is judging become too small to read, and the safe-zone check means nothing at that size. Word taps in a scrolling strip are small targets next to the scroll gesture, so mis-taps cut words. Two strips (words and clips) show the same time range twice, and the user must keep both in sync in his head.
**Smallest change:**
- Touch-up is a full-screen screen with no tab bar. The Producer bar collapses to a mic button.
- The player is full-bleed, with one draggable bottom sheet that holds a single strip: words grouped into clip chips, long-press a chip to swap the take, drag a chip edge to trim.
- The toggles move into a "…" menu.
- Add a v1 acceptance check: every control reachable by the right thumb, captions shown at their true size while editing.

### W8. Five tabs, a Producer bar on every screen, and Film as a tab are more chrome than the loop needs
**Section:** 8 (tabs), 7 (bar "at the bottom of every screen").
**What breaks first:** Film is both a tab and the Today card's only button, so there are two entry points to one camera. A Producer bar on the camera covers the lower frame and fights the teleprompter and the level meter. On the Feed player it breaks the simulated TikTok/Reels chrome the Feed exists to show. Plan holds three sub-parts (Campaigns, Queue, Feed), so Plan is the deepest tab while Today is thin.
**Smallest change:**
- Use four tabs (Today, Discover, Plan, Learn). Film becomes a full-screen camera launched from Today and from script cards.
- Hide the Producer bar on Camera, Feed and Touch-up (Touch-up uses the mic button from W7).
- Move Queue onto Today, where the work-in-progress cards already live.

### W9. "Mac is offline" covers three different faults, and a sleeping MacBook kills long renders
**Section:** 5.2 (bridge "started by hand in v1"), 5.4, 11 risk 8.
**What breaks first:**
- The phone cannot tell apart three faults that need different fixes: the phone's Tailscale is off, the Mac is asleep, or the hand-started bridge is not running (after a reboot, a crash or a closed terminal). The plan shows one message for all three.
- Tailscale reaching the Mac does not wake it. A lid-closed MacBook on battery sleeps, and a 12-to-34-minute master can stop part-way with nothing on the phone.
- The plan never says what the phone shows while a job is held up by the Mac being away.
**Smallest change:**
- Run the bridge from launchd from Phase 1 (Neon had this).
- The bridge holds a `caffeinate -i` assertion while a job runs, and writes a heartbeat into each job so a stopped job shows as "interrupted, resume" and does not hang.
- The phone shows three states: "No network or Tailscale off", "Mac not answering (asleep?)", and "Mac awake, Studio service down" (Tailscale answers, the bridge does not).
- Add a lid-close test to risk 8. `caffeinate -i` stops idle sleep, not lid-close sleep on battery, so the test decides whether the master needs "keep the lid open or on power" in the UI.

### W10. Background progress, the Live Activity and the event stream: the plan assumes the phone keeps receiving events when the app is in the background
**Section:** 5.2 (SSE), 5.3 (Live Activity), 8.3 (upload "survives the app going to the background").
**What breaks first:** an SSE connection can stop when iOS suspends the app. A Live Activity that is updated only from the app's own events then freezes at its last value through a multi-minute render, unless updates come by push. Background `URLSession` uploads have their own rules: they need file-based tasks, the system may delay them, and they behave differently when the user force-quits the app. 4 MB PATCH chunks are a separate request each. Treat all of this as a hypothesis to test on the device, not as a fact.
**Smallest change:** add a Phase 1 test on the iPhone: background the app during upload and during a master render, then check the upload resumes and the Live Activity updates. If either fails, cut the Live Activity from v1, use one local notification when the app returns or the job finishes, and upload one file-backed chunk per background task.

### W11. `timeline-v1` keeps the same truth in two places, and "tap a word to cut" is a split, which 6.3 defers to v2
**Section:** 6.1, 6.3.
**What breaks first:**
- Clips carry `in/out` plus a `words` list, and the top-level `words[]` carries `kept`. A trim drag changes `in/out` but not `kept`. A word tap changes `kept` but has to split the clip around the word. After a few mixed thumb and agent edits the two disagree, and replay or undo picks one of them.
- Splitting is listed as v2, yet cutting a word in the middle of a clip cannot be done without it.
- The `fps` field is per project, while section 3 allows 60 fps footage. A 60 fps source on a `fps: 30` project has no stated rule.
**Smallest change:**
- Make one representation canonical: words with `kept`, the take per line, and per-line pads. Derive clips from it, and let the bridge emit them read-only for the renderers.
- Express `trim` as pad changes, snapped to word and frame boundaries.
- State that `cut_word` may split implicitly.
- Store `fps` per source, and make the output fps a project setting.

### W12 (reads as a NIT: a cost, not a failure). Tailscale Serve is a fine transport, but the token design and the QR pairing add work Serve may already cover
**Section:** 5.2.
**What breaks first:** this costs work more than it fails. With `tailscale serve` (tailnet only), only devices on Devin's tailnet reach the port. Serve may also pass the caller's tailnet identity in request headers (to confirm). The plan still builds a bearer token, a QR pairing screen, storage in ZS Vault, and a Keychain item. The real exposure is a typo that runs `funnel` instead of `serve`, given that a funnel already runs on this Mac. The token does protect against that, so it is not useless.
**Smallest change:**
- Keep the token, and make pairing one step: paste or scan once, with no rotation UI in v1.
- Add one start-up check in the bridge: refuse to serve if the funnel config exposes port 8840 (to confirm the exact command, for example `tailscale funnel status`).
- Optionally log the Tailscale identity header with each request.

---

## NIT

- **N1 (6.1).** 120,000 ticks per second is fine. The engine round trip (ticks to `edl-v1` float seconds and back) should be tested for idempotence in risk 5, so a re-draft does not move cuts by one tick.
- **N2 (8.5).** The approval binds to the video bytes. If a learned default re-renders a scheduled post's master, the approval is silently voided. Say that scheduled posts pin their master, and learned changes never touch them (Sol's rule).
- **N3 (7).** Producer runs on `claude -p` and similar CLIs, so every turn starts a process. Measure turn latency in Phase 2 alongside quota (risk 7). Show the role chip at once, so the wait never looks like nothing is happening.
- **N4 (13.1).** "A number always wins" as the key word conflicts with the hook rule that wants a claim. Let the Mac-owned `captions` array (B1) hold the pick so it can be overridden with one tap.
- **N5 (10).** The Phase 2 demo ("undo that batch once, reapply") needs redo across a batch. State that redo re-runs the B2 rebase check.

---

## Decisions covered

| Decision | Verdict | Simpler alternative | Finding |
|---|---|---|---|
| Phone / bridge / engine split over Tailscale Serve | Keep; harden operations | Same split, bridge under launchd, token-only pairing | W9, W10, W12 |
| Two cut paths (native draft, HyperFrames master) | Highest risk; pin time and caption layout | One renderer: the phone exports the master; the Mac does loudness and QC | B1, W1, W2 |
| `timeline-v1` ticks, one video track plus overlays | Keep ticks; one canonical representation | Integer frames, if capture is pinned to 30 fps | W11, N1 |
| One `ops.jsonl` for thumb and agent | Needs a sequencer, proposals, rev-bound masters | One writer per project at a time; agent output as proposals only | B2, N5 |
| One write lock per project | Wrong scope | One global media-job queue, plus the engine's own writer lock | W3 |
| Engine as a git worktree | Frozen data, two override stores, unknown asset needs | Import modules read-only from the live checkout with a private `ZS_ENGINE_ROOT` | W4 |
| Five tabs plus the Producer bar | Too much chrome | Four tabs, Film as a full-screen action, no bar on camera, feed or Touch-up | W8 |
| Touch-up for one thumb | Does not fit | Full-bleed player, one bottom-sheet strip, a mic button | W7 |
| Where the user waits | First cut waits on upload; master wait undefined | Upload audio first; allow approval of a draft export | W1, W2, N3 |
| Mac asleep | One message for three faults | Three distinct states plus job heartbeats | W9 |
| Learning rules | Can ratchet, oscillate, re-fire; proof metric unguarded | In v1 every change is a proposal; no auto-apply | W5, W6 |
