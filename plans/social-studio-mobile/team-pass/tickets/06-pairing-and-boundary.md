# Ticket 06 — Bridge service, pairing, tailnet-only boundary

Tier: **High** (pair/revoke, device restriction, access), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 1. Estimate 1 d.
Blocked by: 03, 04, 05. Blocks: 07.
Read: A1 and L4 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §1; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/04-risk-review.md` fix 1.

## Build
- FastAPI bridge on `127.0.0.1:8840`, launchd label `com.zs.social-studio-bridge`; `tailscale serve --bg --https=8840` to it, phone-only. At start it reads `tailscale serve status --json` and `tailscale funnel status`, checks every Funnel port's target, and refuses to run if any public route reaches the bridge.
- `GET /v1/health`, `GET /v1/brand`, pair, revoke, re-pair. Media URLs are signed with a separate media-signing key, scoped to one immutable object, with authenticated renewal and Range support. Fixed test vector, injectable clock.
- Redacted query strings and headers. Fixed argv and allowlisted environment for every child. Leave the Funnel on port 10000 alone.

## Acceptance (written before code)
- Another device, a revoked phone and a wrong-object URL all fail.
- No log, Git file or provider call holds a token, key or private payload.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_boundary.py` passes, including: a public route to the bridge on any port blocks startup. `tailscale serve status --json` lists only 8840 to `127.0.0.1:8840`; `tailscale funnel status` shows none to the bridge. Device step: the phone pairs, `https://devins-macbook-pro.tail908c18.ts.net:8840/v1/health` returns 200, a media URL renews and seeks; after revoke it returns 401.

## Created by this ticket
`bridge/`, `test_boundary.py` and the launchd plist are created by this ticket.
