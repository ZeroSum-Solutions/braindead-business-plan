# Ticket 05 — Device install and H.264 mono capture check, both cameras

Tier: **High** (signing, loopback install, media authorization, real capture), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 0. Estimate 0.5 d.
Blocked by: 02. Blocks: 06.
Read: `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/04-risk-review.md` fix 3; PLAN lines 466–470; `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml`.

## Build
- Give the app shell a new bundle ID (team `95537YH484`). The phone must show `available`: `xcrun devicectl list devices` lists it as `unavailable` today.
- Install: `xcrun devicectl device install app --device <id> <path>.app`.
- A capture view for the back and the front camera: 8-bit H.264, 1080x1920, 30 fps, mono AAC 48 kHz, a fail-fast preflight, a Photos prompt.
- Pull a clip: `xcrun devicectl device copy from --device <id> --domain-type appDataContainer --domain-identifier <bundle id> --source <file> --destination '/Users/zero-suminc./Library/Application Support/Social Studio/captures'`.

## Acceptance (written before code)
- Both cameras pass the engine's no-re-encode rule in `cut/ingest.py`.
- Audio and video `start_time` differ by under 33 ms.

## Done check
`xcrun devicectl list devices` prints `available` for the phone. For each camera's clip, `ffprobe` shows h264, yuv420p, 1080x1920, 30 fps, aac, 1 channel, 48000; `bin/engine cut swap-footage '/Users/zero-suminc./Library/Application Support/Social Studio/captures/<clip>' --day 60 --lane real-footage-ss-p0` copies it in; then `cut.ingest.ingest()` on day 60, run in a child process (`uv run --no-project --python 3.12 python -c …`), reports no normalisation (`swap-footage` alone does not test this). `scripts/verify.sh --ticket 05` exits 0 (install and capture only). Owner step: connect and unlock the iPhone, tap Trust, record 30 s on each camera saying one two three with a clap (10 min).

## Created by this ticket
The bundle ID, capture view and `checks/05.sh` are created by this ticket.
