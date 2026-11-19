# Candidate: Video teardown and remake-brief service (JuneYaooo/rea-video)

Source: Video 2 at 15:00-17:00. The host says it works like REA for software: it breaks a video down frame by frame and gives a prompt an agent can use to recreate it.
Date checked: 2026-11-19. Evidence: `.../sources/video2-evidence/github-repo-health-2026-11-19.txt`; README read through the GitHub API (https://github.com/JuneYaooo/rea-video). I did not install or run it.
Category: done-for-you service (ad teardown and remake brief) or internal tool for our video work.

## What it is
An open-source CLI that runs inside Claude Code or Codex. You tell your agent: install the repo, then break down a video. It writes a report (`report.html` or PDF) and a VIDEO.md file (an open format agents read in layers). It says for each shot whether it was filmed, AI-generated or coded, and how to remake it. For AI shots it can reverse-engineer a prompt per shot when you connect a video-capable model (Gemini or Doubao) with a key. It needs ffmpeg and Python 3.10+. ffmpeg is installed here (`/opt/homebrew/bin/ffmpeg`).
Note: our own REA MCP is a different tool (reverse engineering software), only the name is shared.

## License and repo health (gh API, 2026-11-19)
- Apache-2.0 with LICENSE and NOTICE files. 10,842 stars, created 2026-10-29 (three weeks old), last push 2026-11-19, 5 open issues.
- The star count rose very fast. I cannot tell how much of it is organic. Guess: trend-driven.
- The README warns that no crypto token exists for this project and that any such token is not affiliated. That means the name is already used by scammers; do not link our brand to token pages.
- The video-model step needs an endpoint and key. Gemini API is metered, so any key use needs Devin's approval. The tool "works fine without one", with less accurate calls.

## What it does for an SMB
A solo seller can see how a competitor's or a trending ad was made (shots, camera positions, lighting, edit pattern) and get a plan to remake it with their own product, using their own footage or AI video.

## How Zero Sum could sell it
- "Ad teardown and remake brief": the client sends 1-3 reference ads they like; we return a report and a shot list for their product. Fits the Higgsfield lane (images and video on subscription credits) and the BRIEF's media-provider terms check (ZAB-56).
- Better as an internal tool that makes our own video and ad work faster than as a standalone product.

## Price model (guesses)
- One report, one reference ad: $149. 3-ad pack with remake shot lists: $399. No monthly fee.
- Our cost: 30-60 minutes of founder time per ad at first ($100-$200 at the floor), plus subscription tokens and ffmpeg time. Margin is thin until the run is a script.
- Producing the remade video is a separate, much larger job (Higgsfield credits and edit time); do not include it in the base price.

## Rubric scores
| Score | Value | Reason and evidence |
|---|---|---|
| Sellability | 2 | "We tear down an ad for you" is clear, but solo operators rarely buy ad research; they buy a finished video. |
| Demand | 3 | Host sees a "video editing renaissance"; the repo's 10,842 stars show builder interest, not buyer demand. |
| Build cost | 4 | Install, one sample, a report template. Under 15 hours (guess). |
| Run cost | 4 | Local plus subscription lanes; a metered video model is optional. |
| Time to first $ | 3 | Can be offered in two weeks (guess); hard to find buyers. |
| ZS fit | 3 | Fits the Higgsfield and ads side, not the site and AEO core. |
| Moat | 1 | Open source, three weeks old, and a free install for anyone. |
| Risk | 2 | Copying a competitor's ad creative raises copyright and platform-terms issues. Young, fast-changing repo with a scam-token warning. |
Total 22 of 40.

## Quick test
Install it in an isolated folder (`pip install` from a clone in the scratchpad, own directory, `python -I`) and run it on one video we own, with no model key. Time the run and read the report. Pass: the shot list is usable without edits. Do not use a competitor's ad in the test.

## Risks
- Copyright or terms issues when remaking a third party's ad.
- A fast-moving, three-week-old repo.
- Accuracy without a video model is lower, and a key costs money.
- Scam-token noise around the name.

## Current INDEX scores (synced 2026-11-19, after the review pass)

These override the scores above where they differ. Reasons: `INDEX.md` (consistency pass and review pass) and `REVIEW-LOG.md`.

- Row: REA video ad teardown (rank 25 of 41, service)
- Scores: S 2, D 2, B 4, R 5, T 3, F 3, M 1, K 2. Weighted 27.5 of 52.5 (52 of 100).
- Setup: $149 per ad; $399 for 3. Monthly: none. Our cost: 30-60 min per ad.
- Changes: review: D 3->2 (stars only), R 4->5 (one-off)
