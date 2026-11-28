# Scope: Social Studio mobile prototype

Set by Devin on 2026-11-28. This file wins over any older rule it contradicts, for this prototype only.

## What this is

- A prototype for education. It runs on Devin's Mac and is tested on Devin's own iPhone.
- Nothing made in it is posted. Nothing is distributed: no App Store, no TestFlight to others, no public repo.

## What that changes

| Topic | Rule for this prototype |
|---|---|
| Licences | Any open-source code may be used, linked or copied, including AGPL and GPL (Postiz, OpenChatCut, VoiceStudio, palmier-pro). The code never leaves this machine and phone. Keep a `THIRD_PARTY.md` list so a later product knows what must be replaced. |
| Private clones | Structure and code from local study clones (for example the Savee iOS clone) may be used. Same reason, same list. |
| Reverse engineering | REA (`reverse-engineer-anything`) and `reverse-any-video` may be used on shipped apps and reference videos (CapCut, Instagram Edits, creator videos) to learn how features and formats work. |
| Posting | No real post goes out. "Schedule" and "post" run against a local publisher (a simulated feed, or a self-hosted scheduler with no live accounts). Platform review, audit and private-only limits are out of scope. |
| Analytics | With no real posts there are no real metrics. The plan must name the stand-in data source for the self-improvement loop (rehearsal data, a judge panel or virality predictor, public numbers from reference creators). |
| Marketing-engine rules | "A person approves every public post" and "the engine never posts" do not bind the prototype, because nothing is public. The byte-bound approval flow may be kept as a feature to demonstrate. |
| Growth method | Use the growth skills on disk: `marketing-loops`, `social`, `reverse-engineer-marketing` (in `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/`) and `100m-leads`. |

## What does not change

- New paid vendors (Monid, ScrapeCreators) are Devin's spend decision. Plan them as optional.
- No billed `api.anthropic.com` or `api.openai.com`. Models run through the subscription lanes.
- Secrets come from ZS Vault only.
