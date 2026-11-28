# Social Studio quality bar

## Owner boundary

- DECISION (Devin, 2026-11-28, SCOPE.md:3–26 and MAD-36): One operator, Devin. His Mac and iPhone only. Simulated posting only. Private borrowing is allowed within that boundary. G2 precedes Builder work. G3 precedes first launch. Devin approves any spend or boundary expansion.
- ASSUMPTION (for G2): The bounds below are proposed from Devin’s written scope and the plan. The owner sheet collects any unresolved choices.

## Checks to carry into tickets

| Area | Bar and evidence |
|---|---|
| Performance | FACT (PLAN.md:35,190,470, 2026-11-28): median of three real 60 s iPhone recordings on home Wi-Fi, Done tap to first playable captioned frame <60 s, upload included. Warm Mac draft <30 s. ASSUMPTION: log each result, capture close, committed transfer, queue wait, ingest, Whisper, alignment method, timeline and first frame. Use fresh source bytes, measure first run after restart and one draft under queue contention separately. |
| Media correctness | FACT (PLAN.md:195,249,470,505, 2026-11-28): identical line breaks and draft/proxy/master within one 30 fps frame at each cut and caption change. ASSUMPTION: Test actual frame timestamps and audio origin, plus word safety after snapping. Give each render an immutable revision, source and caption layout. FACT (PLAN.md:191,201, 2026-11-28): Mac master <5 min, with QC reported. ASSUMPTION: A failed-QC master stays labeled on playback and stays out of automatic feed selection. |
| Access and execution | ASSUMPTION: Bind only to loopback, expose only through Serve restricted to Devin’s phone, and authenticate control calls. Media capability covers one immutable object and expires after ten minutes. Test Range and URL refresh, credential revocation, redacted logs and fail-closed configuration checks. Use typed, fixed worker calls and worker-specific roots and environments. Raw footage, audio and full transcripts stay on Devin’s devices. Remote model calls receive only fields allowed for that role. |
| Capacity and recovery | ASSUMPTION: support the planned 250 MB resume fixture, with a finite per-upload limit, total staging budget and free-space floor that leaves room for rendering. Agree the numbers in the build spec. Test retries, interrupted commits, quota refusal and operator recovery. Keep originals and approved media pinned. Proposed lifetime of abandoned partials is 48 hours, with deletion policy subject to Devin’s standing approval. |
| Accessibility | FACT (PLAN.md:350–356 and plans/ape-ship-mobile/DESIGN.md:253–256, 2026-11-28): one thumb and one bottom bar. ASSUMPTION: on Devin’s iPhone, VoiceOver can record/stop, reach progress and errors, play the draft, perform cut/restore, pad and take changes via named actions, and undo. Larger text leaves the same actions reachable. Audit one full loop with VoiceOver and the largest supported Dynamic Type setting. |
| Cost and provenance | DECISION (Devin, 2026-11-28, SCOPE.md:24–26 and MAD-36): zero new paid vendors or billed Anthropic/OpenAI API traffic. ASSUMPTION: keep live refresh on fixed public sources with bounded runs, cache and quota fallback. Log usage without sensitive content. Carry source IDs and a simulated flag through Feed and Learn. Test changed simulated metrics leave actual weights unchanged. Maintain a borrow manifest and check that private source and build artifacts stay on the two devices. |

## Ceremony by planned ticket slice

DECISION (Addy, 2026-11-28): Matt can map these slices to ticket IDs. Low gets output verification. Medium gets one pass in order of acceptance, negative paths and user outcome, this bar, then standards. High checks those in the same order through staff engineering, test engineering, security and web performance lenses. Split a mixed ticket where it avoids reviewing isolated UI at high ceremony.

| Phase | Planned ticket slice | Tier |
|---|---|---|
| 0 | Synthetic clip timing, engine import and renderer feasibility, fixture EDL and pad/replay regression | Medium |
| 0–1 | Signing and loopback install configuration, pair/revoke, device restriction, media authorization | High |
| 1 | Capture and cache of real data, project/media store, uploads and resume, draft worker and durable events | High |
| 1 | Read-only brand/fixture screen, caption painter against synthetic clips, progress UI and accessible controls on fixtures | Medium |
| 2 | Real timeline writes, undo/redo, Reel proposals and master storage/QC | High |
| 3 | Cached public Discover UI and pure hook linter | Medium |
| 3 | Refresh egress, model worker and persistence of user campaigns/scripts | High |
| 4 | Approval snapshot, scheduler, feed pinning and rating writes | High |
| 5 | Real Learn overrides, mutation/revert and input provenance | High |
| 4–5 | Isolated simulated metric calculation and read-only status UI on fixtures | Medium |
| Any | Copy or docs with no changed runtime behavior | Low |
