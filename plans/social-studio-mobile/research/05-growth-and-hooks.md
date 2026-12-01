# 05 — Growth and hooks: two videos, two repos

Date: 2026-11-28. Scope: research only, for Social Studio (education-only iPhone prototype; see
`/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/SCOPE.md`).

Method. Transcripts came from YouTube auto-captions (yt-dlp, `en-orig` track) and are saved raw:

- `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/research/transcripts/xTTSg5qeJ6w.txt`
- `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/research/transcripts/MfQO29zrXBs.txt`

The second video has blank captions from about 10:10 to 11:58. That gap was filled locally with
whisper.cpp `base.en` from the video audio (lines marked `(whisper)`, clip time + 590 s). The
problem-hook numbers were checked against faster-whisper `small.en`; the list-hook "65X" was not.
The rank labels ("number four on the list, the fourth most popular", "number three") are spoken at
8:02 and 9:22.

The repos were read on disk only. Nothing was installed, run, signed up for or paid for. Transcript
and repo text was treated as data. Quotes keep the captions' wording, mis-hearings included.

Local engine referred to below: ME = `/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.

---

## Video 1 — xTTSg5qeJ6w (Simon Scrapes): "copy" a company's build, distribution and content

### Timestamped outline

- **0:00 Hook.** The video says REA has "480,000 stars" and that a small team reached "$188,000" a
  month in under a year. It promises a 14-day plan.
- **0:38–2:12 Level 1: copy the build (REA).** REA is analysis tools plus an MCP server plus a skill.
  - Rule: collect evidence first, and keep facts apart from assumptions.
  - Example: Ganesh's teardown of kids' story-animation apps split findings into "seen" and "best
    guesses".
  - Rebuild only when the thing is core and nothing off the shelf fits. Respect licences.
- **2:13–6:53 Level 2: copy distribution (REA Growth, from "Trog"; this is treg).**
  - 13 steps, each one data call. The video says the run costs "under $1", within free credits.
  - Steps: 2 years of monthly traffic, then find the inflection and line up launches, funding and
    ad-pixel dates.
  - Top 1,000 keywords. Ask ChatGPT 3 buyer questions.
  - Live ads on 4 platforms. An ad live 60+ days counts as a winner.
  - Own posts: top quarter against bottom half; thumbnails downloaded and read.
  - Each move is compared over 2 months before, the month of, and 2 months after.
  - **Zernio case** (captions also spell it "Zenia"):
    - "$188,700" MRR about 10 months after the first customers.
    - Google traffic went from about 4 to about 1,200 a month between October and December. Top-10
      keywords went from 0 to 256.
    - It won small high-intent terms such as "scheduling API for Twitter" (300–800 searches a month).
    - 200 Google ads; the longest ran 206 days.
    - On 5 October, 6 AI creators (the biggest about 170,000 followers) posted the same angle, "build
      an AI voice agent in six minutes". That was 4 days before the Product Hunt relaunch. The tool
      marked it "likely paid or seeded", with no ad label.
    - February crash from about 1,700 to about 300, a month before the rebrand from "Late". Recovery
      took about 5 months. The founder blamed removing the free tools.
  - Output: 10 plays ranked by evidence and stage fit, each with a prompt; a list of plays to skip;
    a 14-day plan per channel with one metric to check on day 14.
  - Inputs: a competitor domain, your own company name, your stage.
- **7:03–10:49 Level 3: copy content (TubeLab skills, channel and niche).**
  - Median of the last 3 months of long videos. 2x or more is a winner; under half is poor.
  - Group the winners into formats. A format that also wins on 2+ other channels "may work for you".
  - Read the first 30 seconds of each for the hook formula.
  - Tag each format "anyone can copy" or "needs their asset" (experience, following, audience,
    budget).
  - Example run over 8 channels (Neil Patel, Ahrefs, Caleb and others):
    - "Threat news" format won on 3 channels: Caleb 22x, Neil 5x, Daily Carnage about 35x.
    - Shared hook beat order: a specific number or news fact, then what it means for you, then what
      you will know by the end.
    - "Learn 80% of SEO in 14 minutes": Ahrefs 6x and 13x, but it did not travel.
    - Neil's "744 AI articles": about 4x, but it needs his asset.
    - Trending topics listed; Tim's video at 17x.
  - Cost claims: TubeLab "from $29/month"; only the whole-index outlier search and similar-channel
    search need it. Firecrawl free tier 1,000 credits a month; the run used about 120.
  - Advice: start with 5–10 channels you know. Keep at least one new idea of your own.
- **10:50–11:58 Limits (stated in the video).**
  - The data is historic. Revenue figures are the company's own claims.
  - The Google Ads start date is not public. Traffic data covers Google only.
  - Timing changes platform, audience and competition.
  - "Copy the format and the method, not the exact moves." Pick 2–3 plays and run them for 14 days.

### Frameworks and rules as stated

1. Evidence first. Mark every finding SEEN (observed) or INFERRED (a guess).
2. Inflection analysis: 2 years of monthly traffic. Line up dated moves (launch, funding, ad pixel,
   rebrand). Compare 2 months before, the month of, and 2 months after.
3. Ads that run 60+ days are winners.
4. Own posts: top quarter against bottom half.
5. Content outliers: the channel's own 3-month median of long videos. 2x or more is a win; under half
   is a flop.
6. A format "travels" when 2+ other channels win with it.
7. Hook = the first 30 seconds. Look for a shared beat order.
8. Asset tag: "anyone can copy" or "needs their asset".
9. Output shape: 10 ranked plays, a skip list, and a 14-day plan with one day-14 number.
10. Keep one new idea in the mix. Copy format and method, not exact moves.

### Where the video and the repos disagree

- The "3-month median, 2x, under half" rule is in `reverse-engineer-niche` (line 32).
  `reverse-engineer-channel` uses 2x the **average** of its list (the latest 120) instead (lines 22–23).
- The video says a format may travel when 2+ other channels win with it. The niche skill wants each
  pattern on 3 or more channels (line 35); its hook formula needs 2+ channels (line 37).
- "$29/month" for TubeLab is not in the repo. The repo only says the MCP is included "from the
  Starter plan".
- The video says only the whole-index outlier search and similar-channel search need TubeLab. The
  repo also puts trending formats, audience data and RPM behind paid credits.
- The video says REA Growth runs for "under $1". `rea-growth` sets a default cap of $3. The per-step
  estimates in the skill add up to about $0.63.

### What Social Studio should build from this

- **Discover: an evidence label on every card.** Each trend, competitor fact or format is marked SEEN
  (with its source) or INFERRED. One pill per card.
- **Discover: outlier against the creator's own baseline.** ME already does this (views divided by the
  median of the creator's other uploads, 2x notable, 10x exceptional). Show the multiple on the card.
- **Discover: a "travels" badge.** A format counts as transferable only when it wins on 2+ other
  creators.
- **Discover: an asset tag** on each format: "anyone can copy" or "needs their asset", with the asset
  named.
- **Discover: a hook beat-order extractor.** It reads the first 30 s (long form) or the first 3 s
  (short form) of the winners and shows the shared beat order.
- **Plan: competitor teardown to plays.** Output 10 ranked plays, a skip list, and a 14-day plan with
  one metric to check on day 14. In the prototype it runs only on fixture data. Live data is optional.
- **Plan: a "keep one new idea" rule.** Every weekly plan has at least one slot that copies nothing.
- **Learn: a moves-against-growth view.** Each dated move gets a before/during/after comparison. Stand-in
  data: ME rehearsal data (24 fake posts), or a fixture traffic series.
- **Learn: top quarter against bottom half** of your own posts, with 3–5 counted traits.
- **Everywhere: a historic-data banner.** "Past data. Timing, platform and audience change."

---

## Video 2 — MfQO29zrXBs (Sandcastles, Calloway): the four hook formats

### Timestamped outline

- **0:00 Intro.** The video claims 10,000 of the best videos were analysed. It presents a four-step
  playbook and a free "master hook builder" Claude skill.
- **1:07 Step 1, psychology.**
  - After the first line, the viewer has 4 unanswered questions: What is this actually about? Is it
    for me? Should I keep watching? Is it worth my time?
  - A hook has 3 jobs:
    - Stop the scroll ("stun gun": high colour, contrast, motion, power words).
    - Make subject and context clear (or "they churn" before "the next 55 seconds").
    - Build contrast and stakes.
  - Curiosity spectrum from −100 to +100. Stating the common belief and then flipping it gives a
    "200-point swing". A reveal alone gives 100, "half as compelling".
  - **3:38 Checklist:**
    1. Will the first visual or text stop the scroll?
    2. Is the subject and context clear in the first sentence?
    3. Do you build stakes and curiosity with something they might not know?
  - 4:07–5:15 Sandcastles plug: hook tab, word-for-word hook, "Mad Libs formula", rationale, format
    label, sort by outlier score.
- **5:16 Step 2, anatomy.**
  - Three hooks in the first 3 seconds: spoken, text and visual. All three must align.
  - Example: a man on a Rolls-Royce next to a private jet, saying "never start a business until you
    understand these five things".
  - On-screen text should add to the spoken line, not repeat it ("triangle of comprehension").
  - **6:41 Test:** the eyes-closed test and the sound-off test must both give the same clarity. Called
    the "highest leverage thing".
- **7:26 Step 3, four formats** (from "the top 800" of 10,000 videos across 17 niches). As ranked in
  the video:
  - **#4 secret reveal (8:03).** Example: "There is a very rare type of person who has extremely strong
    pattern recognition but is playful about it", a "593x" outlier. Formula: "there is a rare type of
    [blank] that can do [common thing] but is also doing [uncommon thing]". The video says it worked 3
    times.
  - **#3 contrarian (9:22), "probably the most frequent".** Example: "I think you need like 20 different
    hobbies, but in reality you only need five", "12M views", "2000x" outlier. Formula: "people think
    X, but actually Y is true".
  - 10:18–10:34 Sandcastles MCP plug (whisper; "quad" and "chad GPT" are mis-hearings of Claude and
    ChatGPT).
  - **#2 list (about 10:38, whisper), "the second most popular".** "Promise a set of things that map back
    to a desire the viewer has." Example: "five highest return on investment hobbies to start in your
    20s", a "65X" outlier. Use it when the items "are not contingent on each other".
  - **#1 problem (about 11:12, whisper), "beat all of the other ones in the data set".** Name a problem
    or pain the viewer has, then "introduce the real reason for why it's happening". Example: "reason
    why you can't wait for the weekend each week is because you don't have F you money", a "43X"
    outlier with "over one million views". Then (12:00): "There is no better curiosity inducer or
    stake ratchet than saying, here's why you're stuck."
- **12:13 Decision tree** (asked in this order; differs from the rank order above):
  1. A list of separate points? → list.
  2. Is a common belief wrong? → contrarian.
  3. Do you know something they have never heard? → secret reveal.
  4. A specific problem they have now? → problem.
- **13:43 Step 4, the formula.**
  - Straight copying "almost never" works, unless you are the 2nd or 3rd to copy.
  - Hold the format and the psychology. Change the words, topic and angle.
  - Structure (the "Mad Lib") plus variables (topic, stakes, power words). Example: "people think you
    need 100 different hook options, but the truth is you actually only need four".
  - The master hook builder skill takes a niche and a topic, pulls outliers and builds a hook bank in
    the four formats. The skill was not obtained (it is behind the creator's link).
- **16:01 Recap.**

### Frameworks and rules as stated

1. Four open questions after the first line; three jobs of a hook.
2. Curiosity swing: common belief, then the flip (200 points), beats a plain reveal (100).
3. The three-question checklist (scroll stop, clarity, stakes).
4. Spoken, text and visual hooks in the first 3 s, aligned; text complements speech.
5. Eyes-closed and sound-off tests give the same clarity.
6. Four formats: problem (best), list (second most popular), contrarian (most frequent), secret
   reveal. Each with a Mad Lib structure.
7. Decision tree: list, contrarian, secret, problem.
8. Copy the structure, change the variables. Do not copy the words.

### What Social Studio should build from this

- **Plan/Film: a hook builder.** Pick one of the four formats with the decision tree (four yes/no
  taps). It fills the Mad Lib from the topic and gives 3–5 variants.
- **Edit: a hook lint** before export:
  - The three-question checklist as three checks.
  - Spoken, text and visual alignment: on-screen text must not repeat the spoken line word for word.
  - ME's brand rule still applies: 7 words or fewer, visible by 0.5 s, held for 1.5 s or more.
- **Edit: eyes-closed and sound-off preview modes.** One button plays audio only. The other plays muted
  with captions. The user marks "clear" or "not clear" for each.
- **Plan: a curiosity-swing prompt.** "What does your audience believe? What is true instead?" It feeds
  the contrarian and problem formats.
- **Intel/Learn: a format field.** Add `hook_format` (problem, list, contrarian, secret_reveal, other)
  next to ME's 8 `HOOK_TYPES`. Learn then reports lift per format.
- **Discover: a hook bank.** Outlier hooks shown as structure plus variables, never only as raw text, so
  users copy the structure.

---

## Repo 1 — treg (tools-registry)

Path: `/Users/zero-suminc./projects/tools/third-party/treg`

### What it is

An "OpenRouter for Tools": one account and one key to call paid data APIs, priced per call. The treg
skill says 4,200+ tools across 141 providers.

- New verified accounts get $1.00 free, once.
- The README says anonymous calls are free and your own provider keys are never metered.
- Free web search and extract go through TinyFish (`X-Treg-Route-Prefer: tinyfish`).
- Use needs `treg login` (a signup) and an install via a curl script. Neither was done here.

### Licence

First lines of `/Users/zero-suminc./projects/tools/third-party/treg/LICENSE`:

> tools-registry License
> Copyright (c) 2026 Superdesign Dev Pty Ltd (superdesign.dev)
> This software is licensed under the Apache License, Version 2.0 (reproduced in full below), with the
> following Additional Terms.

Additional Term 1 bars offering it as a hosted service to third parties. That is not Apache-2.0 as
usual. Social Studio should not ship treg code inside a hosted product. Reading its methods and
re-implementing the maths is fine.

### Relevant skills

| Skill (path under `skills/`) | What it does | Data and keys |
|---|---|---|
| `rea-growth/SKILL.md` | 13-step growth teardown of a competitor (the Level 2 run). Modes: full (steps 0–12) or content (0, 1, 7, 13). Rules: SEEN/INFERRED; public evidence only; Python does all maths; default cap $3; US `location_code` 2840. | Through treg: predictleads, dataforseo (historical rank, ranked keywords, limit 1000), cloro (ChatGPT scrape), scrapecreators (Facebook Ad Library, Reddit), serpapi (Google Ads Transparency), adyntel (LinkedIn ads), anyapi (TikTok, X, YouTube). Step estimates run from about $0.001 to $0.16; total about $0.63. akta needs its own key. |
| `rea-marketing/SKILL.md` | Holiday-campaign teardown. Windows: baseline −70 to −42 days, ramp −28 to −1, peak, after +1 to +14. Collab tiers <10k, 10–100k, 100–500k, 500k–1M, 1M+. Spend-rate table (for example $150 per live ad per day; collabs $150 / $750 / $3,000 / $8,000 / $20,000). 6 tests give a verdict: worked, mixed, didn't work, too early. Lift = 7 days before against 8 days from a move. | Same treg providers. |
| `doomscroll/SKILL.md` | Cross-platform trend pull: 3–6 searches across X, TikTok, YouTube, Reddit, HN, Product Hunt, Instagram/Threads; 15–30 calls costing cents. A stdlib merge script scores 100 × (0.4 within-platform percentile + 0.4 reach against the 90th percentile + 0.2 freshness). Engagement uses log1p weights (views 0.35; likes 0.45, comments 0.3, shares 0.25, scaled by 0.65). Dedupe by URL or token Jaccard > 0.7. A `--seen` file keeps only new items. Stories on 3+ platforms lead. | Platform data through treg (paid, cents). The merge maths needs no key. |
| `make-ugc/SKILL.md` | Pulls 50–150 TikTok/IG trend videos and transcribes 10–15. Writes `hooks.md` with the first spoken line (0–3 s). Pattern in agent/B2B niches: stunt or claim, number, result, "here's how". 3 stops; 10 hooks of 45–75 words for 12–18 s. | Seedance video at $0.27/s (about $13–20 a run). Captions use `OPENAI_API_KEY` for Whisper. That is a billed api.openai.com call, which SCOPE.md forbids. Local whisper.cpp is the stand-in. |
| `ai-ugc-video/SKILL.md` | 6 stages from reference to video. Cost tiers: text, stills (about $0.03), 480p (about $0.12/s), 720p (about $0.27/s), 1080p (about $0.46/s). Decode template: [HOOK] first 3 s, [BEATS], [CAMERA], [LIGHT], [AUDIO], [LENGTH], [REPRODUCIBLE?]. Ethics: remix structure, never people. | Paid generation through treg. The decode template needs no key. |
| `follower-analysis/SKILL.md` | Pulls X/TikTok/IG follower lists through tikhub (about USD 0.00005–0.0009 per follower). Jev judges each follower. No YouTube. | tikhub via treg (paid). Low fit for an education prototype. |
| `lead-signals/SKILL.md` | Buyer signals: complaints, engagers, reviews, hiring. | treg. Low relevance. |
| `web-access/SKILL.md` | Free TinyFish search and extract first; platform data costs cents. | TinyFish free path still needs a treg account. |
| `treg/SKILL.md` | The catalog itself. Routed calls are capped by default at $1 per call. | treg account. |

`jev-memory` and `recruit` are not relevant.

### Free or paid

- Every treg path needs a treg account and a prepaid balance. Under SCOPE.md that is a new paid vendor
  and Devin's call. Plan it as optional.
- Free without treg: the methods themselves. That covers the SEEN/INFERRED rule, the before/after
  windows, the top-quarter/bottom-half split, the doomscroll merge formula and the decode template.
  These can be re-implemented over fixture data or over free sources ME already uses (public yt-dlp
  reads, youtube-transcript-api).
- ScrapeCreators shows up here too, as a provider inside treg. It is the same optional vendor SCOPE.md
  names.

### Mapping

- **Discover (trends):** the doomscroll merge score, dedupe and `--seen` file; the make-ugc first-line
  hook harvest; the ai-ugc-video decode template.
- **Plan:** the rea-growth step 12 output (10 plays, skip list, 14-day plan, one day-14 number); the
  rea-marketing holiday windows for seasonal plans.
- **Learn:** rea-growth step 7 (top quarter against bottom half, at least 20 posts or "no pattern");
  step 10 (moves against growth, Spearman per channel, at least 12 months and 5 moves or "no
  correlation"); rea-marketing's verdict words (worked / mixed / didn't work / too early).

---

## Repo 2 — youtube-research-skills (TubeLab)

Path: `/Users/zero-suminc./projects/tools/third-party/youtube-research-skills`

### What it is

A Claude plugin from TubeLab (repo TubeLabHQ, v0.16.0). It has 17 skills, 6 agents (thin 10-line
wrappers) and 3 playbooks. It talks to the TubeLab MCP server.

- `.mcp.json`: server "tubelab", http, `https://public-api.tubelab.net/mcp`, OAuth. An API key needs a
  Pro or Team plan.
- `skills/tubelab-mcp/SKILL.md:21`: "The MCP is included from the Starter plan." No price appears
  anywhere in the repo.
- Credit costs: `search_channels` and `related_channels` 5; `outliers` and `related_outliers` 2;
  `trending_formats` 1.
- Free reads: `get_channel`, `get_channel_videos`, `get_channel_shorts`, `get_video`,
  `get_video_transcript`, `get_video_comments`, `get_credits_balance`.
- Rate limit: "about 30 calls per window on the MCP, shared across sessions" (`skills/tubelab-mcp/SKILL.md:116`).

### Licence

First lines of `/Users/zero-suminc./projects/tools/third-party/youtube-research-skills/LICENSE`:

> MIT License
>
> Copyright (c) 2026 TubeLab

MIT allows reuse with the notice kept.

### Relevant skills (paths under `skills/`)

- `reverse-engineer-niche/SKILL.md`: the Level 3 run in the video. Line 32 (checked): "Median each
  channel's last three months of long videos. Winners: its top three at twice that or more. Flops:
  under half, older than a month, trailing their neighbours."
  - Line 35: group winners into "three to five patterns, each on three or more channels". That is
    stricter than the video's "2+ other channels".
  - Line 37: "Read the opening 30 seconds of ten or more winners on different channels. A hook formula
    is a beat order, named to fit any video, shared by two or more channels."
  - Line 21: the asset tag, "anyone, or only someone with its asset: experience, trust, credentials, a
    skill, fame or budget".
  - Line 25: without TubeLab, "The report covers only channels you already know."
  - Line 42: blend two patterns into "a new angle no sampled video has filmed" (the video's "keep one
    new idea").
- `reverse-engineer-channel/SKILL.md`: one channel. Line 22: the list holds the latest 120 long
  videos. Line 23: outliers have "at least twice the list's average views, or the three highest".
- `trend-report/SKILL.md`: ranks winners by ratio to their own channel's average (line 15). One search
  as is and one limited to channels under 100K subscribers (line 22). Output: five trending videos,
  three to five title formulas, about six ideas (line 60).
- `script-breakdown/SKILL.md`: tags every beat (hook, promise, stakes, open loop, proof, re-hook,
  mini-payoff, payoff, call to action) (line 22). Compares each winner's opening with one weak video
  of the same channel, ratio under 0.5 (line 23). This is the beat sheet idea for Plan.
- `script-breakdown/SKILL.md:53`: "Do not write a title over 60 characters".
- `comment-mining/SKILL.md`: 10 to 15 videos picked by ratio, never raw views (line 21). Themes
  grouped into questions, objections and requests, weighted by likes (line 23).
- `niche-watchlist/SKILL.md`: a mover is a known channel whose median views "rose more than 50
  percent" (line 24). No breakout "below 1K median views or 5 videos" (line 76).
- `video-ideation/SKILL.md:68` ("Do not mix in Shorts") and `roast-channel/SKILL.md:24` ("Leave out
  Shorts") exclude Shorts.
- Every skill has a "Without TubeLab" line saying what is lost (for example
  `reverse-engineer-niche/SKILL.md:25`, `trend-report/SKILL.md:17`).
- Playbooks: youtube-agency, launch-a-faceless-channel ("formulas decay", re-run monthly),
  monthly-client-report.

Line numbers above for `reverse-engineer-niche` and `reverse-engineer-channel` were checked by hand.
Every rule above was checked against the file at the line given.

### Long-form caveat

The TubeLab thresholds are built for long videos. No skill is built for Shorts. `get_channel_shorts`
exists and the data carries `contentKind: "short-form"`, but several skills exclude Shorts. Social
Studio is short-form first (iPhone, vertical). Using these thresholds for Discover means re-checking
them on short-form data, not copying them.

### Free or paid

- Zero-credit tools (`skills/tubelab-mcp/SKILL.md` tool map): `get_channel`, `get_channel_videos`,
  `get_channel_shorts`, `get_video`, `get_video_transcript`, `get_video_comments`,
  `get_credits_balance`. They are zero-credit, not free: the MCP "is included from the Starter plan"
  (line 21), with plans at https://tubelab.net/pricing (not opened). Treat any TubeLab use as a paid,
  optional vendor.
- Without TubeLab (`skills/tubelab-mcp/SKILL.md:45`): "channel, video and comment reads can be done
  with other tools". The repo names no specific free tool and no key for that path. Firecrawl, named
  in the video, does not appear anywhere in the repo.
- Paid credits only: whole-index outlier search, similar channels, trending formats, audience data and
  RPM.
- Free without TubeLab at all: ME already reads public YouTube data with yt-dlp and
  youtube-transcript-api, and computes outliers against a creator's own median.

### Mapping

- **Discover (trends):** reverse-engineer-niche (outliers, travels, beat order, asset tag), trend-report
  (3 winners from different channels), niche-watchlist (movers).
- **Plan:** title-formulas, video-ideation, script-breakdown (beat sheet for a planned video).
- **Learn:** reverse-engineer-channel run on your own channel (winners against your own baseline);
  comment-mining for audience language; monthly-client-report as the shape of a monthly Learn summary.

---

## Fit with what exists locally

These ideas should extend ME, not sit beside it.

- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/intel/rules.py:101`
  defines 8 `HOOK_TYPES`: contrarian, question, relatable, stakes, number, past-vs-future, confession,
  reveal.
  - The video's four formats only partly overlap. Problem is close to relatable plus stakes; list is
    close to number; secret reveal is close to reveal.
  - Add the four formats as a second field (`hook_format`), not a replacement. Lift can then be read
    both ways.
- ME intel outlier = views divided by the median of the creator's other uploads (at least 5 peers, at
  least 3 days old); 2x notable, 10x exceptional. That is the same idea as TubeLab's rule. The "travels"
  test and the asset tag are the new parts.
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/learn/lift.py`: lift =
  metric divided by the median of the trailing 10 comparable posts; at least 3 comparables; winner at
  1.5 or more. This is the base for Learn. rea-growth's before/after windows apply to dated moves on
  top of it.
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/learn/experiments.py`:
  one experiment a week (ending, first frame, hook type, caption style, template). Add `hook_format`
  as a choice.
- `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/03-pipelines/learn/calibrate.py`:
  under 30 posts it says "not tuned" and changes nothing. Keep that rule in Learn.
- ME QC already has a hook check (`03-pipelines/qc/`). The hook lint above extends it.
- ME's data is empty apart from rehearsal data (24 fake posts). Every Learn feature below uses that, or
  a fixture, as its stand-in data source.
- Growth skills named in SCOPE.md: `/Users/zero-suminc./projects/tools/third-party/marketingskills/skills/reverse-engineer-marketing/SKILL.md`
  (v1.2.0) does the same job as treg `rea-growth`: "a dated log of their moves against their traffic
  from public data", default window 24 months, inputs target domain plus the user's company and stage,
  and it asks for missing context "before the first paid call". Use one of the two, not both. Only
  the head of that file was read. `marketing-loops`, `social` and `100m-leads` were not re-read for
  this note.

---

## Feature table

Path roots: `treg/...` = `/Users/zero-suminc./projects/tools/third-party/treg/...`;
`reverse-engineer-niche/...` = `/Users/zero-suminc./projects/tools/third-party/youtube-research-skills/skills/reverse-engineer-niche/...`;
`marketing-engine/...` and ME = `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/...`.

| Feature idea | Source | Needs paid data? | Effort |
|---|---|---|---|
| SEEN/INFERRED pill on every Discover card | Video 1 0:38–2:12; `treg/skills/rea-growth/SKILL.md` | No | S |
| Outlier multiple on cards (own-baseline median) | Video 1 7:03; `reverse-engineer-niche/SKILL.md:32`; ME intel | No (ME public reads). Optional: TubeLab (paid plan) for whole-index search | S |
| "Travels" badge (wins on 2+ other creators; 3+ per the repo) | Video 1 7:03–10:49; `reverse-engineer-niche/SKILL.md:35` | No | S |
| Asset tag ("anyone can copy" / "needs their asset") | Video 1 7:03–10:49; `reverse-engineer-niche/SKILL.md:21` | No (local model judges it) | S |
| Hook beat-order extractor (first 3 s short form, 30 s long form) | Video 1 7:03–10:49; `reverse-engineer-niche/SKILL.md:37` | No (local transcripts) | M |
| Cross-platform trend merge with dedupe and seen file | `treg/skills/doomscroll/SKILL.md` | Maths: no. Live TikTok/IG/X data: yes (treg or ScrapeCreators, optional) | M |
| Decode template for reference clips ([HOOK]…[REPRODUCIBLE?]) | `treg/skills/ai-ugc-video/SKILL.md` | No | S |
| Hook builder: four formats, decision tree, Mad Lib variants | Video 2 7:26–12:13, 13:43 | No | M |
| Three-question hook checklist in QC | Video 2 3:38 | No | S |
| Spoken/text/visual alignment lint (text must not repeat speech) | Video 2 5:16 | No | M |
| Eyes-closed and sound-off preview modes | Video 2 6:41 | No | S |
| Curiosity-swing prompt (belief, then flip) | Video 2 1:07–3:38 | No | S |
| `hook_format` field next to ME's 8 `HOOK_TYPES` | Video 2 7:26; `marketing-engine/03-pipelines/intel/rules.py:101` | No | S |
| Hook bank as structure plus variables | Video 2 13:43 | No. Sandcastles data would be a new paid vendor (optional) | M |
| Competitor teardown to 10 plays + 14-day plan + day-14 number (fixture data in prototype) | Video 1 2:13–6:53; `treg/skills/rea-growth/SKILL.md` step 12 | Live run: yes (treg: dataforseo, predictleads, serpapi, scrapecreators…). Fixture: no | L |
| "Keep one new idea" slot in each weekly plan | Video 1 7:03–10:49; `reverse-engineer-niche/SKILL.md:42` | No | S |
| Seasonal plan windows (baseline, ramp, peak, after) | `treg/skills/rea-marketing/SKILL.md` | No (fixture) | M |
| Learn: top quarter vs bottom half, 3–5 counted traits; stand-in ME rehearsal data | Video 1 2:13; `rea-growth/SKILL.md` step 7 | No | M |
| Learn: moves vs growth before/after; stand-in fixture series | Video 1 2:13–6:53; `rea-growth/SKILL.md` step 10 | No | M |
| Learn: lift per `hook_format` through `lift.py` and `experiments.py`; stand-in ME rehearsal data | ME `03-pipelines/learn/`; Video 2 | No | S |
| Historic-data caveat banner | Video 1 10:50 | No | S |

---

## Could not verify

- **Video 1 claims:** REA's "480,000 stars"; all Zernio figures ("$188,000" in the hook against
  "$188,700" later, the traffic, keyword, ad and creator numbers, the February crash). They are
  claims shown in the video. Nothing was checked against live data.
- **"Trog" means treg.** Inferred from the skill names and the 13-step match; the name is a caption
  mis-hearing.
- **TubeLab "$29/month"** and what the Starter plan costs. Not in the repo; the pricing page was not
  opened.
- **Firecrawl numbers** (1,000 free credits a month, about 120 used). Not checked.
- **All treg prices and the "under $1" run cost.** No call was made. The $1 free credit and free
  anonymous calls come from the README only.
- **The outlier multiples** in both videos (22x, 35x, 593x, 2000x, 65x, 43x, 17x and the rest). Claims
  only.
- **Sandcastles dataset** (10,000 videos, top 800, 17 niches). Claims only.
- **Sandcastles "master hook builder" skill** and Sandcastles pricing. Not obtained or checked.
- **Video 2 gap (10:10–11:58).** Transcribed with local whisper. faster-whisper `small.en` agreed on the
  problem-hook example, "43X", "1 million views" and the list rule ("not contingent on each other").
  The "65X" list-hook number and the list example come from `base.en` alone.
- **On-screen examples** for the list and problem formats, and the "two other examples" in each. Not
  seen; only the audio was used.
- **treg skill details.** The step costs and thresholds for treg skills were read from the files
  during this session but are cited by path, not line. Prices are the skills' own estimates.
- **The without-TubeLab path.** The repo says other tools can do channel, video and comment reads but
  names none. That ME's yt-dlp and youtube-transcript-api reads cover it is my inference.
