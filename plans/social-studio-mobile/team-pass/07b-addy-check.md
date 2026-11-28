# CHANGES · Bounce 1 of 2

DECISION (Addy, 2026-11-28). Matt's spec carries all five fixes at §4 A1–A5. The tickets need the checks below. Post-only pinning meets fix 4's design for the read-only Schedule scope (`05-spec.md:82,89,97,110`). The Post tests still need to prove that pinning survives retries and later edits.

## Code-risk changes

Evidence dated 2026-11-28. Ticket paths are relative to this report. Run proposed tests from the app root after G2. Here `test_NAME.py` denotes `python3 -m unittest discover -s bridge/tests -p test_NAME.py`.

1. **Boundary · 01/06/08/12.** FACT (`05-spec.md:64,79`, `tickets/06-pairing-and-boundary.md:8–17`): L4 signs with the pairing token, A1 requires a separate key, and the ticket checks the Funnel port instead of its target. DECISION (Addy, 2026-11-28): Make A1 authoritative in L4 and require phone-only Serve, target inspection across all Funnel ports, immutable-object signatures and authenticated renewal. Pass in `test_boundary.py`, `tailscale serve status --json` and `tailscale funnel status`: a public route to the bridge on any port prevents startup, other devices and revoked or wrong-object requests fail, the paired phone renews and seeks, and private payloads and credentials stay out of logs, Git and provider calls.

2. **Local media and tiers · 02–05, 13, 17.** FACT (`tickets/03-nine-cuts-stop-rule.md:3,8–10`, `tickets/05-device-signing-capture.md:17`, engine `cut/common.py:54–69`, `cut/cli.py:280–284`): `ss-p0` fails the private-lane guard and `cut script` requires a file and matching lane. DECISION (Addy, 2026-11-28): Use `real-footage-ss-p0` and private storage from the first write, including pack JSON/HTML. Pass via the nine `cut status` checks, `swap-footage` and Git status including untracked files: all nine packs and the capture probe succeed and no private artifact appears. Set 03 High. Tickets 02/04 use real speech via `03-verification.md:62`. Make their fixture fully synthetic to keep Medium. Set 13/17 High for real script/post/log access (`tickets/13-stubs-discover-plan-schedule.md:9,19`, `tickets/17-learn-charts.md:8`), or confine their scope to fixture UI behind existing reviewed interfaces. Other listed tiers stand. Pass when headings and actual inputs agree.

3. **Upload · 07–09.** FACT (`tickets/07-upload-picker-script.md:10–18`, `tickets/09-draft-player-ui.md:9–16`): repeat finish and airplane mode leave crash and background recovery unproved. DECISION (Addy, 2026-11-28): In `test_upload.py`, overlap retries and interrupt commit/enqueue. Matching bytes produce one source/job, mismatched retransmission, invalid media, wrong project and low disk produce no runnable source. On a locked iPhone, reattach before resuming the 250 MB fixture, then reopen with an expired event cursor. Pass when bytes match and one playable draft reconciles. Claim notification only with separate device proof.

4. **Timing and parity · 04/05/08/09/12.** FACT (`tickets/08-draft-worker.md:8,18`, `05-spec.md:86,93`): a receipt can substitute for passing, and queue priority conflicts with `PLAN.md:182`'s serial queue. DECISION (Addy, 2026-11-28): Define what happens to an active master. In `phase0.py` and the ticket 09 device loop, log cold/warm/busy, cache and aligner, upload and queue times. Pass at median <60 s for three fresh 60 s takes, explicitly idle if needed. Check both cameras for no re-encode, identical line breaks and one-frame phone/proxy/master alignment, and keep rejected recordings with the line to refilm. Time the selected fallback through transfer, loudness and QC. After draft and master, compare live-tree hashes including ignored files.

5. **Revisions and Post · 10/14.** FACT (`tickets/10-timeline-ops-undo.md:8–17`, `tickets/14-post-to-feed-rating.md:8–17`): race and later-master checks leave changed retries and approval changes uncovered. DECISION (Addy, 2026-11-28): In `test_revisions.py` and `test_approval.py`, simulate a lost response. Identical retries apply once, changed reuse of an ID and invalid or stale batches write zero, undo restores exact timeline content, and changed caption/media/destination requires a fresh Post. Feed plays pinned bytes and failed-QC masters stay out of defaults.

6. **Word safety and Learn · 11/15.** FACT (`tickets/11-touchup-screen.md:10–17`, `tickets/15-distiller-baseline.md:8–16`, `G2-owner-sheet.md:28`): checks miss clipped neighbors and 3-of-4 conflicts with the approved 2-of-3 gate. DECISION (Addy, 2026-11-28): In `test_policy.py`, fail atomically on negations and clipped neighbors, with whole-sentence coverage. In `test_distill.py`, distinguish the prototype gate from continuing cadence. Training replays and simulated metrics leave evaluation counts and weights unchanged. Show insufficient evidence with no disjoint holdout. Keep refresh and classifier deferred in A5. Qualify the owner-sheet learning claim (line 9) on passing the real-log gate.

7. **Phase 0 verification · 02/05.** FACT (`tickets/02-scaffold-and-verify.md:10–20`, `tickets/05-device-signing-capture.md:17`, `03-verify.proposal.sh:48–52,68–79`): 02 invokes bridge suites before 06 creates the bridge. 05 invokes full-loop timing before 08/09 build it. DECISION (Addy, 2026-11-28): Give 02 a scaffold-only invocation and 05 an install/capture invocation. Wire full device verification after 09. Pass when every command is runnable at its ticket boundary and a missing required check fails.

## Platform holds

DECISION (Addy, 2026-11-28). No new platform hold. Native, tailnet-only, simulated feed.

## Second opinion

FACT (Gemini 4 Neon CLI, 2026-11-28). Timed out at 90 seconds. No findings kept or dropped. Jev was skipped under the no-spend rule.

## Idea

ASSUMPTION · In scope now · Use the same clap/flash clip for parity and a failed-QC Post rehearsal. Ticket 02 already budgets the fixture. Allow one extra device run, about 10 minutes.

## Verify pass

FACT (revised spec, tickets and local engine checks, 2026-11-28). Status reflects the written acceptance checks.

1. APPLIED — Boundary. `05-spec.md:66,81` and `tickets/06-pairing-and-boundary.md:8–17` specify and test the separate key, all-port target check, phone-only access, renewal and privacy.
2. NOT APPLIED — Local media and tiers. The lane and tiers match the board (`05-spec.md:22,104`). Ticket 03's unquoted script path splits at spaces and its day-01 status command prints only the latest version (`tickets/03-nine-cuts-stop-rule.md:8,18`, engine `cut/cli.py:162–173`). The lane ignore rule leaves 38 already tracked day-01 pack files tracked (`tickets/02-scaffold-and-verify.md:9`, local `git ls-files`). Ticket 17 requires a read endpoint absent from ticket 15 (`tickets/17-learn-charts.md:8`, `tickets/15-distiller-baseline.md:7–10,19`).
3. APPLIED — Upload. `tickets/07-upload-picker-script.md:10–18` adds interrupted commit, overlap, validation and locked-phone recovery. `tickets/09-draft-player-ui.md:17` covers expired-cursor recovery and separate notification proof.
4. NOT APPLIED — Timing and parity. The board's queue and idle-Mac rules are in `G2-owner-sheet.md:25`. Ticket 08 requires a first captioned frame before 09 builds the player and timed loop (`tickets/08-draft-worker.md:4,19`, `tickets/09-draft-player-ui.md:4,8–11`).
5. NOT APPLIED — Revisions and Post. The revision checks are in `tickets/10-timeline-ops-undo.md:13–18`. Post requires fresh approval for caption, media and destination changes, but its done check only names a generic later edit and a new master (`tickets/14-post-to-feed-rating.md:10,17`).
6. APPLIED — Word safety and Learn. `tickets/11-touchup-screen.md:10–17` and `tickets/15-distiller-baseline.md:8–16` cover the cases. Deferral and the qualified claim are in `05-spec.md:112` and `G2-owner-sheet.md:9,27`.
7. APPLIED — Phase 0 verification. `tickets/02-scaffold-and-verify.md:10–19` gives 02 a scaffold check, `tickets/05-device-signing-capture.md:18` limits 05 to install and capture, and `tickets/09-draft-player-ui.md:17` starts full device verification.

HOLD

## Board close-out (2026-11-28)

The verify pass ended HOLD on changes 2, 4 and 5. The two-bounce cap bars another round, so the board wrote and applied fixes for the defects Addy named (the fixes are the board's design, not Addy's):
- Ticket 03: the script path is quoted; the day-01 check lists `v1` and `v2` and checks tracked files are unmodified.
- Ticket 02: the ignore rule stays `real-footage*/`; the 38 tracked day-01 files stay tracked and must be unmodified.
- Tickets 15 and 17: ticket 15 now creates the read endpoint `GET /v1/learn/summary` that ticket 17 uses.
- Tickets 08 and 09: the Done-tap-to-first-captioned-frame timing moved to ticket 09, where the player exists. Ticket 08 logs the bridge-side time. Ticket 09 is now High and blocks ticket 10, so the 60 s gate cannot be skipped.
- Ticket 14: the done check names changed caption, changed media and changed destination as three cases.
Addy has not re-read these edits. Lauren's verify pass was PASS.
