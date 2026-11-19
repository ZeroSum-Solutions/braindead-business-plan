# Distribution research: publish, schedule, measure, email, AEO

Date: 2026-11-19. Scope: IG Reels, TikTok, YouTube Shorts, LinkedIn, X, plus warm/cold email and AEO tracking.
Rule that governs everything below: a person approves every public post, every send to a real person and every new spend. Tools here queue or draft only. Nothing auto-publishes.

Evidence grade: "Confirmed" = read on the vendor or platform doc page during this research. "Vendor claim" = vendor page or marketing text, not tested. "Unverified" = secondary source only or not fetched. Section 9 lists every unverified item.

## 1. Bottom line

1. Start on Buffer free (3 channels: IG, TikTok, YouTube). It has an API key on every plan, a GraphQL API, an MCP server and a queue mode. $0 new money.
2. Keep self-hosted Postiz (AGPL-3.0) as the $0 long-term option. File the TikTok, Meta and YouTube app applications now, because audits take weeks.
3. Store analytics in a local SQLite file, one row per post, joined to the generation-spec JSON (hook, pillar, script, Higgsfield job ID). This is Cody Schneider's "prompt JSON joined to performance" loop for organic content, with no ClickHouse and no Airbyte.
4. LinkedIn and X stay manual (or draft-only) until the first approved post proves the loop. X API costs money per call (see section 5).
5. Add Zernio (about $18/mo for 5 channels) only if Devin approves the spend and a live test shows it returns TikTok retention and follow data that the free path does not.
6. Email follows ZAB-40/41: separate sending domains, SPF/DKIM/DMARC, one-click unsubscribe, spam rate under 0.1%. Mailboxes and any sending platform cost new money.
7. AEO tracking follows research/06 and research/07 (20-prompt baseline) and ZAB-109 (`tools/aeo/`). No new vendor needed.

## 2. Scheduler and publisher comparison

| Tool | Licence / model | Price (checked) | Platforms | API / MCP | Analytics | Approval-gate fit | Evidence |
|---|---|---|---|---|---|---|---|
| Buffer | Hosted SaaS | Free: 3 channels. Essentials about $5 per channel per month | IG, TikTok, YouTube, LinkedIn, X and more (MCP lists 12 platforms) | GraphQL at https://api.buffer.com, API key on every plan, MCP, CLI, Explorer | `aggregatedPostMetrics` (postCount, reactions, comments baseline, more types only when every channel in the filter supports them); personal API key only | `createPost` with `mode: addToQueue`; video via public URL in `assets`; `thumbnailOffset` for IG, TikTok, Pinterest | Confirmed (developers.buffer.com, 2026-11-19) |
| Postiz | AGPL-3.0, self-host | $0 self-host (you pay hosting). Hosted pricing page saved, not read | IG, TikTok, YouTube, LinkedIn, X, more | Public API and MCP | Daily totals only (not per-post retention) | Draft and approval flow, you own the data | Confirmed for licence, Docker, API, analytics page. Pricing unverified |
| Mixpost | Lite MIT; Pro one-time | Pro $299, Enterprise $1,199 | Major networks | Laravel app, self-host | Basic | Fits, but needs your own platform apps | Vendor claim |
| Zernio (was Late / getlate.dev) | Hosted SaaS | About $18/mo for 5 channels (2 free, 3 at $6) | IG, TikTok, YouTube, LinkedIn, X | REST API | TikTok analytics docs list a retention curve (up to 61 points), completion rate and follows at T+24 to 48h via a Business-app lane | Fits | Docs page read. Data claims are vendor claims, need a live test |
| Metricool | Hosted SaaS | Free: 20 posts per month, no LinkedIn or X. Starter from EUR 16 | Many | MCP page saved, not read | Strong dashboards | Fits | Partly verified |
| Ayrshare | Hosted API | $149 and up | Many | REST | Yes | Fits, expensive | Vendor claim |
| Native APIs | Free | $0 (X is metered) | One each | One app and one review per platform | Best data | Needs your own code | See section 3 |

Why hosted tools matter for TikTok: a hosted tool ships an app TikTok already audited. A self-owned TikTok app posts private-only until audited. That decides whether Day 1 (Mon 2026-11-23) can post publicly.

## 3. Platform approval map (native APIs)

- TikTok Content Posting API: needs `video.publish` scope plus a separate audit. Unaudited clients post private-only, 5 users per 24 hours, no back-fill. Audit takes weeks. Source: developers.tiktok.com content-posting docs (checked 2026-11-19).
- Instagram / Meta: Standard Access works for your own accounts. Needs a Business or Creator account and a Meta app. Reels insights: `views`, `reach`, `saved`, `shares`, `ig_reels_avg_watch_time`, `reels_skip_rate` and others. Source: Meta Graph API docs.
- YouTube Data API: projects created after 2020-07-28 must pass an audit to lift the private-only lock (secondary sources plus Google quota page; audit-form URL returned 404). YouTube Analytics API gives `averageViewPercentage` and audience retention.
- LinkedIn: `w_member_social` scope for member posts. Video may need partner access. Unverified.
- X: pay-per-use. Create post $0.015 per request, with a URL $0.200. Owned reads $0.001 per resource. This is new money.

## 4. Analytics ingestion and the learning loop

Target: one local SQLite file, `marketing-engine/07-outputs/learning/loop.sqlite` (path proposal, not created).

Tables:
- `generation_spec`: spec_id, created_at, pillar, hook_text, hook_type, script_json, higgsfield_job_ids (JSON), model, template_id.
- `post`: post_id, spec_id, platform, platform_post_id, scheduled_for, approved_by, approved_at, published_at, url, utm_campaign.
- `metric_snapshot`: post_id, captured_at, hours_since_publish, views, reach, likes, comments, saves, shares, avg_watch_s, completion_pct, retention_curve_json, follows_gained, link_clicks.
- `review`: week_start, post_id, verdict, note, next_action.

Mapping of Cody's loop to organic:
- His ad loop: prompt JSON per creative, joined to ad performance, then the agent writes the next batch from the winners.
- Ours: generation_spec = his prompt JSON. metric_snapshot = his performance table. The weekly Monday review replaces his daily ad-budget decision. UTM links give link-click and signup attribution without an ad platform.
- Snapshots at 24h, 48h and 7d. TikTok retention data lags 24 to 48h per the Zernio docs.
- The agent proposes the next week's hooks from the top quartile. A person approves the batch.

Per-source feasibility:
- Buffer: aggregate only, personal key. Fine for totals, not retention.
- IG Graph API: per-reel insights, free, needs Meta app.
- YouTube Analytics API: per-video retention, free, needs audited project for public posting.
- TikTok: retention and follows need `video.insights` (Business-app lane via Zernio per vendor claim) or manual export from TikTok Studio as a fallback.
- Postiz: daily totals only.

Cheapest robust path: IG and YouTube per-post data from free native analytics APIs, TikTok by CSV export from TikTok Studio on Mondays until a live test of Zernio proves worth $18/mo.

## 5. New-money flags (all need Devin's yes before spending)

| Item | Cost | Needed when |
|---|---|---|
| Zernio | about $18/mo for 5 channels | Only if TikTok retention data is required and the free path fails |
| Buffer paid channels | about $5 per channel per month beyond 3 | If LinkedIn or X move into Buffer |
| Mixpost Pro | $299 one-time | Not recommended |
| Ayrshare | $149 and up | Not recommended |
| Metricool Starter | EUR 16 and up | Not recommended |
| X API | $0.015 per post, $0.200 with URL, $0.001 per owned read | Only if X goes automated |
| Sending mailboxes | about $6 to $7.20 per user per month each | ZAB-40/41, before cold sends |
| Email platform (Instantly, Smartlead) | Not priced here, unverified | Skip unless warm-up proves necessary |
| Postiz hosting | Varies by host; runs on existing machine for $0 | Only if moved off the Mac |

No spend is already approved by this document.

## 6. Email (ZAB-40/41 alignment)

Order of work comes from `plans/v3-launch-plan-jan14.md`: domains, warm-up, then sends. This research adds:
- Authentication: SPF, DKIM and DMARC on every sending domain, one-click unsubscribe header, spam-complaint rate under 0.3% hard limit, target under 0.1%. Gmail and Yahoo bulk-sender rules date from 2024. Microsoft Outlook enforcement is reported from 2025-05-05, with details disputed across sources (unverified).
- Warm-up: Instantly and Smartlead are hosted. Warmbly is Apache-2.0 and self-hostable (vendor claim, not tested).
- Source quality warning: most email-deliverability pages found are vendor marketing. Treat numbers as directional. Verify against Google's sender guidelines before launch.
- Approval gate: every send to a real person is queued and approved by a person. Warm-up traffic between our own mailboxes is not outreach, but a person still approves the setup.
- Cheapest stack: Google Workspace or equivalent mailboxes ($6 to $7.20 per user per month), own sending script with a send queue and a per-send approval flag, free warm-up through manual replies for the first weeks. A paid warm-up tool is optional and needs Devin's yes.

## 7. AEO citation tracking (ZAB-109)

- research/06-aeo-tools picks: aeo.js, gtm audit, Aperture. research/07-aeo-baseline sets the 20-prompt baseline.
- ZAB-109 builds `tools/aeo/`. Distribution adds one table to the same SQLite file: `aeo_check` (prompt_id, engine, checked_at, cited_us, cited_urls_json, position). Weekly run, results join the Monday review.
- No new vendor. Metered engines only from the OK list in `~/.claude/billing-lanes.md`.

## 8. What beats the video briefs and why

- Briefs lean on paid ad-style analytics stacks (ClickHouse, Airbyte) and on hosted multi-platform tools. A local SQLite file does the same join with no hosting and no cost at our volume (a few posts a day).
- Cody's loop needs ad spend to produce signal fast. Organic signal is slower (24h to 7d), so the loop runs weekly, not daily.
- Posting through hosted tools beats building on raw native APIs for Day 1, because their apps are already audited.
- Buffer's MCP and GraphQL API let the agent draft into a queue, which is the approval gate by design. Direct auto-publish is never used.
- Postiz as the later migration path keeps the $0 floor and removes vendor lock-in.

## 9. Unverified items and test plan

Unverified:
1. Zernio TikTok retention, completion and follows data (vendor docs only).
2. Postiz hosted pricing (page saved, not read).
3. Metricool MCP capability (page saved, not read).
4. Buffer rate limits (the rate-limits page failed to scrape).
5. Buffer per-post retention fields (only aggregate metrics confirmed).
6. YouTube audit rules after 2020-07-28 (secondary sources; audit form 404).
7. LinkedIn video posting access.
8. Microsoft Outlook enforcement details.
9. Warmbly capabilities and licence.
10. All email tool pricing.

Live tests, all human-approved, none run yet:
- Buffer: connect one channel, create one draft with `mode: addToQueue`, confirm it does not publish without a person.
- Buffer: run `aggregatedPostMetrics` after the first approved post.
- Zernio: free tier, one TikTok account, read analytics at T+48h. Costs $0 if inside the 2 free channels (vendor claim).
- IG Graph: pull `ig_reels_avg_watch_time` for one reel.

## 10. Sources (checked 2026-11-19 unless noted)

- https://developers.buffer.com/guides/introduction.html
- https://developers.buffer.com/examples/aggregate-post-metrics.html
- https://developers.buffer.com/examples/create-video-post.html
- https://buffer.com/api
- https://buffer.com/mcp
- https://docs.zernio.com/platforms/tiktok/analytics
- https://docs.postiz.com (API intro and analytics pages)
- https://postiz.com/pricing (saved, not read)
- https://metricool.com/metricool-mcp-claude/ (saved, not read)
- https://developers.tiktok.com (Content Posting API)
- https://developers.facebook.com/docs/instagram-platform (insights)
- https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits
- https://docs.x.com (pay-per-use pricing)
- https://support.google.com/a/answer/81126 (Gmail bulk sender guidelines)
- Local: `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/video-briefs/`, `research/06-aeo-tools/README.md`, `research/07-aeo-baseline/README.md`, `plans/v3-launch-plan-jan14.md`
