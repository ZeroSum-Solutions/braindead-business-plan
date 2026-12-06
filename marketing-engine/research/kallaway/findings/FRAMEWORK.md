# Analysis framework: why Kallaway's short-form videos win

Written 2026-11-29 by the planner (Fable 5.2). Inputs: `accounts/tiktok-ranked.csv` (633 TikToks,
2022-09-11 to 2026-11-27), `accounts/yt-shorts-ranked.csv` (315 Shorts, views only), the pilot
breakdown `breakdowns/tt-3d-printed-home/`, and `sources/joseph-transcript.txt`.
The dissection set is in `findings/dissection-set.csv`.

```mermaid
flowchart TD
  A[Catalogue per platform] --> B[Classify: organic, sponsored, likely boosted]
  B --> C[Rank organic within era: x era median + share rate]
  C --> D[Dissection set: hits, pairs, baselines, paid controls]
  D --> E[Gate: rea-video with speech + VLM review on the pilot]
  E --> F[Per-video variable sheet]
  F --> G[Compare groups: hit vs baseline vs paid]
  H[Title tests on 582 organic posts] --> G
  I[Joseph's 17 scene types + Kallaway's own method] --> G
  G --> J[Hypothesis verdicts: supported, mixed, rejected]
  J --> K[PLAYBOOK.md + Sol audit]
```

## 1. Ranking rule

Rank within a platform, never across. Three steps: classify, split by era, score.

### 1.1 Classify each post (TikTok)

| Class | Rule | Count | Note |
|---|---|---|---|
| `boosted` (likely paid reach) | views >= 300k AND engagement < 3% AND share rate < 0.1% | 32 | 15 of them in 2026, 10 in 2025 |
| `sponsored` (brand post, organic reach) | not boosted, and the caption has `#ad`, `partner`, `sponsor` or an `@brand` mention | 19 | 15 have engagement >= 3%; the largest has 168k views |
| `organic` | everything else | 582 | median 30.9k views, median share rate 0.56% |

Why this replaces the PLAN.md rule (">2M views and <1% engagement"):
- It catches 16 of the 32. The 2M cut misses 13 boosted posts between 300k and 2M (ChatGPT Work 2.0M at 0.06%, verv.fm 1.8M, Gemini Omni 1.6M).
- The 1% cut misses three Adobe posts at 1.3 to 2.3% engagement whose share rate is 0.01%.
- Share rate is the cleanest signal. Boosted posts sit at 0.00 to 0.06%; the organic median is 0.56%.
  People do not share ads.
- The `engagement < 3%` clause keeps two real organic posts with low shares (CosMc's 1.5M at 11%,
  Rihanna halftime 600k at 6%) out of the boosted class.

All three classes are "likely": nothing in the data proves a boost. Only 14 of the 32 boosted posts
carry a brand marker in the caption, so the caption alone is not a usable test.

Size of the effect: the 32 boosted posts hold **215.6M of the account's 443.9M TikTok views (49%)**.
Any ranking by raw views is half advertising.

### 1.2 Eras

| Era | Dates | Content | Organic n | Organic median | Organic >= 1M |
|---|---|---|---|---|---|
| A | 2022-09 to 2023-12 | Business and culture stories ("business of X"), first AI news wave | 247 | 23.6k | 29 |
| B | 2024-01 to 2025-12 | "Insane tech" and "Scientists just..." stories | 241 | 38.8k | 23 |
| C | 2026-01 to now | AI-tool news plus brand posts; science stories continue | 94 | 33.7k | 5 |

Half-year medians are too noisy to use (11.6k in 2024H1, 78k in 2024H2), so the era is the unit.

### 1.3 Score (TikTok organic only)

`hit score = log10(views / era organic median) + log10(share rate / 0.56%)`

- Floor: views >= 500k and >= 10x the era median (82 organic posts pass).
- Rank inside each era; take the top of each era, not the global top. A global list is 2023 posts.
- Views say how far the algorithm pushed it. Share rate says how much viewers wanted others to
  see it. Likes and total engagement track views (correlation about 0.5) and add little.
- Posts younger than 14 days are not ranked (counts still move).

What the rule selects (top 5 per era):

| Era | Top by hit score |
|---|---|
| A | Animated content (7.6M, 1.26% shares), Microsoft Office AI (5.8M, 1.46%), Messi (11.8M), Taylor Swift music business (6.3M), Eras Tour stage (7.3M) |
| B | 3D-printed home (11.7M), Ironman suit (9.8M), night-vision contact lenses (2.6M), brain-cell computers (2.2M), reverse aging (1.6M, 2.2%) |
| C | Claude brain surgery (1.1M, 2.15%), reverse aging repost (1.1M), cancer vaccine (1.1M), Terafab (2.3M), plastic bottles into cookies (989k) |

### 1.4 YouTube Shorts

Views only, so: rank by x median (median 2.4k; 13 Shorts >= 100k, 4 >= 1M). Classify each Short
through its TikTok twin (title match). A Short with no organic TikTok twin and a brand in the
title (Copilot Studio 926k, Adobe Firefly 564k) is treated as `sponsored` until engagement data exists.

### 1.5 Instagram, X, LinkedIn (when the data arrives)

Same three steps. Instagram: use plays, likes and comments; shares and saves are not public, so use
comments per play and flag any reel with a "comment the word" CTA (it inflates comments). Rank
`@kallaway` and `@kanekallaway` as two separate accounts.

## 2. Dissection set

14 picked now (12 TikTok, 2 Shorts). 2 to 4 Instagram slots stay open.

| # | Group | Video | Why |
|---|---|---|---|
| 1 | organic_hit | TT 7428977458147249450: 3D-printed $99k home | Era B top hit, 11.7M, 88.6k shares. Opens "This company 3D printed an entire neighborhood"; the $99,000 price comes at 51 s. Pilot already run |
| 2 | organic_hit | TT 7243957380323478830: Messi, business of sports | Era A top by views, 11.8M. The "business of [celebrity]" template |
| 3 | organic_hit | TT 7259928144126283050: Animated content | Top hit score, 96k shares (most on the account). Also #2 on Shorts |
| 4 | organic_hit | TT 7420442236481047850: Russian Ironman suit | 9.8M in 46 s: the shortest top hit |
| 5 | organic_hit | YT R1bn__sNAaM: Nolan, Oppenheimer bomb | Top Short (8.6M). TikTok twin 5.0M at 10% engagement. Low share rate (0.23%) |
| 6 | organic_hit | TT 7513943703199681823: brain-cell computers | 2025 "Scientists are..." template, 12.9% engagement, most comments, 93 s |
| 7 | repost_pair_hit | TT 7676104609177423134: Terafab | Era C top organic by views, 2.3M |
| 8 | repost_pair_baseline | TT 7698366238614932766: Terafab repost | Same story, same 83 s, 60 days later: 39.9k |
| 9 | baseline_median | TT 7695757032971914527: AI satellites | 34.0k. Same template and engagement as the hits, no breakout |
| 10 | baseline_median | TT 7686279705795841310: ChatGPT edits videos | 89.5k, 2.7x the era C organic median. Unsponsored AI-tool news: the organic twin of the paid AI-tool posts |
| 11 | paid_control | TT 7645299083573267742: OpenAI solved math | 43.1M at 0.09% engagement, no ad tag |
| 12 | paid_control | TT 7690630566726618399: Gemini Live agentic | 15.2M at 0.04%, 119 s |
| 13 | paid_control | TT 7470255441038134571: Agentforce | 5.5M at 0.05%, brand-voice caption, 2025 |
| 14 | platform_split | YT cvR3mWP-4z0: Neymar contract | 1.2M on Shorts, 43.3k on TikTok. The control for the Messi hit |
| 15-18 | instagram | open | Pick with the 1.5 rule; at least one talking-head reel in the style Joseph describes |

Rules for the dissectors:
- **Pair check first (7 and 8):** compare duration, first frame and audio. If the files are the
  same, dissect once and record "distribution, not craft". If they differ, the differences are a finding.
- **Do not dissect a video twice.** 3 and 5 have twins on the other platform; one breakdown each.
- **Reserves** (use when a download fails or a pair turns out identical):
  TT 7272554854541724974 Thursday Night Football AI (highest share rate, 3.14%),
  TT 7706903339807640863 Claude brain surgery (era C top score),
  TT 7313596632610786602 Mr Beast Christmas gifts (era A celebrity flop, 16.9k),
  YT zFcsXAEfKTE AI Agent Audit (929k on Shorts, 43.5k on TikTok; talking-head education line),
  TT 7449882461791685934 CapCut Commerce Pro (`#ad` with 7.5% engagement: a sponsored post that viewers accepted).
- More repost pairs exist and cost little to compare by title and stats alone: order sunlight
  (9.2M in 2024-10, 613k in 2025-12), dream headset (2.4M, 554k, 609k), reverse aging (1.6M, 1.1M).

## 3. Per-video variable sheet

One row per video in `findings/variables.csv` (to be created by the synthesis agent). Source column:
**A** = rea-video measures it without help, **V** = needs the VLM review pass or a human look,
**T** = needs the transcript (speech was `not_installed` in the pilot), **M** = from the catalogue.

### Hook (0 to 3 s)
| Variable | Values | Src |
|---|---|---|
| `hook_words` | Exact spoken words to the first full stop | T |
| `hook_text_overlay` | Exact on-screen text in 0 to 3 s, and whether it repeats the voice or adds a second message | A |
| `hook_visual` | What is on screen in frame 1 and at 1 s (subject, motion, face or no face) | V |
| `hook_type` | One of: `curiosity_gap`, `bold_claim`, `question_to_viewer`, `news_just` ("X just..."), `this_thing` ("This company/engineer..."), `number_or_price`, `authority` ("Scientists..."), `contrarian`, `how_to` | T+V |
| `hook_named_entity` | Celebrity, brand or none; position in seconds of first mention | T |
| `hook_number` | First number or price said or shown, and when | T+A |
| `time_to_first_cut_s` | End of shot 1 (pilot: 0.50 s) | A |
| `shots_in_first_3s` | Count (pilot: 4) | A |
| `time_to_topic_clear_s` | Second at which a new viewer knows the subject | T |

### Rhythm and picture
| Variable | Values | Src |
|---|---|---|
| `duration_s`, `shot_count` | Pilot: 60.4 s, 58 shots | A |
| `cuts_per_10s` | Whole video, and per third (0-33%, 33-66%, 66-100%) | A |
| `median_shot_s`, `longest_shot_s` | Pilot: 0.90 s, 3.46 s. Note what the longest shot shows | A |
| `talking_head_share` | Share of duration with Kallaway on camera | V |
| `broll_share` and `broll_source` | Share and type: news/stock footage, screen recording, 3D render, AI video, graphic | V (the tool's `made~` guess is unreliable, see risks) |
| `scene_type_sequence` | Ordered list using Joseph's 17 types (section 3.1); `none` when no type fits | V |
| `visual_change_rate` | Seconds between any visual change (cut, zoom, overlay in); the pilot key-frame list gives it | A |
| `camera_motion` | Share of shots with pan, zoom or push | A |

### Text and captions
| Variable | Values | Src |
|---|---|---|
| `caption_style` | Words per caption chunk, position, font weight, colours, highlight colour, box or outline | A (confirm on frames) |
| `caption_coverage` | Share of speech that is captioned | A+T |
| `keyword_labels` | Count and list of large labels separate from captions (pilot: "3D PRINTING", "AFFORDABLE HOMES") | A |
| `text_events_per_10s` | Pilot: 157 text items in 60 s | A |
| `design_fundamentals` | Joseph's five (layout thirds, cinematic text, palette with red accent, dotted/half-tone background, shape theory): yes/no each | V |

### Sound
| Variable | Values | Src |
|---|---|---|
| `voice` | On-camera, voice-over or both; words per minute | T (the tool's voice-source guess is unreliable) |
| `voice_coverage` | Share of duration with voice (pilot: 72%) | A |
| `music` | Present, BPM, enters at, ducks or drops at which beats, ends before video or not | A |
| `sfx_per_10s` and `sfx_types` | Whoosh, pop, riser, hit; what each lands on (cut, text, number) | A, count to verify (pilot files disagree: 2 vs 5) |
| `silence_beats` | Any pause > 0.4 s and what follows | A+T |

### Story
| Variable | Values | Src |
|---|---|---|
| `beats` | Timestamped list using: `hook`, `stakes` (why care), `context`, `mechanism` (how it works), `proof` (number, name, footage), `twist` (but/however), `implication` (what it means for you), `payoff`, `cta` | T+V |
| `open_loops` | Each question raised and the second it is answered; count open at 25/50/75% | T |
| `rehooks` | Lines that restart curiosity mid-video ("but here's the crazy part"), with timestamps | T |
| `numbers_count` | Prices, sizes, dates said or shown | T+A |
| `payoff_time_pct` | Where the hook's promise is paid, as % of duration | T |
| `ending` | `hard_stop`, `loop_to_start`, `opinion`, `question`, `cta` | T+V |
| `cta` | None, follow, comment keyword, link, brand mention; second it starts | T+V |
| `brand_mentions` | First brand mention time and count (key for the paid controls) | T |

### Topic and outcome
| Variable | Values | Src |
|---|---|---|
| `topic_angle` | `business_of_celebrity`, `insane_tech_object`, `science_breakthrough`, `ai_tool_news`, `company_story`, `brand_demo` | T |
| `viewer_stake` | `money`, `status/identity`, `wonder`, `fear`, `utility`, `fandom` | T |
| `share_trigger` | Who would the viewer send it to and why: `fan_identity`, `useful_to_coworker`, `wow_object`, `debate` | judged |
| `views`, `x_era_median`, `eng_rate`, `share_rate`, `comment_rate`, `class`, `era` | From the catalogue | M |

### 3.1 Joseph's 17 scene types (from `sources/joseph-transcript.txt`, 04:13 to 07:45)

1 one-object showcase, 2 iPhone or video showcase, 3 multiple-videos showcase, 4 listicle and
chapters, 5 script animations, 6 graphs and numbers, 7 personal-brand animations, 8 Claude and AI
prompt scenes, 9 element pipeline, 10 UI elements and selectors, 11 user illustrations, 12 brain
animations, 13 circular lines, 14 line roadmap, 15 calendar animations, 16 artistic illustration in
the centre, 17 CTA end card ("comment the word").

Joseph's five fundamentals: layout (cinematic text in the upper third, animation in the centre,
masked speaker at the bottom), cinematic text with underline, palette (dark grey or off-white ground
with a red accent), two backgrounds (dark dotted with vignette, light half-tone with grid), shape theory.

These names are from the transcript only. The teardown agent's notes are the authority once written.

## 4. Hypotheses

### 4.1 Already tested on the catalogue (582 organic TikToks)

Captions are not the spoken hook, so these are weak signals to confirm in the breakdowns. First
proof: the 3D-home caption is a question with a price ("Would you pay $99,000..."), but the video
opens on the statement "This company 3D printed an entire neighborhood" and shows the price at 51 s.

| Finding | Evidence |
|---|---|
| "Scientists..." captions outperform everything | 12 posts, median 462k views (organic median 31k), median share rate 1.34% |
| "This [company/engineer/thing]..." beats questions | "This..." 165 posts, median 43.5k, 0.80% shares. Question captions: 53 posts, median 18k, 0.33% shares |
| Length does not predict views | Correlation of duration with log views = 0.05. Top hits run 46 to 93 s |
| Comments do not predict views | Comment rate correlates at -0.26 with log views. Share rate +0.36, like rate +0.49 |
| Celebrity framing is not enough | Messi 11.8M and Swift 6.3M, but Neymar 43k, Mr Beast 17k to 124k (2023-24), Swift vs Ticketmaster 6k |
| The same story can do 2.3M or 40k | Terafab pair; order-sunlight 9.2M vs 613k; dream headset 2.4M vs 554k vs 609k |

### 4.2 To test in the dissection set (n = 14 to 18: descriptive, not statistical)

1. **H1 Concrete-object hook.** Hits open on a physical thing you can see within 1 s, named in a
   plain statement ("This company 3D printed an entire neighborhood", "Ironman suit"). Baselines and
   paid posts open on an abstract product or feature. Test: `hook_visual`, `hook_type`,
   `time_to_topic_clear_s`. Pilot: fits (object on screen at 0 s, topic clear by 2.8 s). A number or
   price in the hook is not part of H1: the pilot holds its price back (see H8).
2. **H2 Share trigger, not engagement bait.** Hits give the viewer a reason to send the video to one
   named kind of person (a fan, a coworker, a parent) and have no comment CTA. Test: `share_trigger`,
   `cta`, share rate. Paid posts have a product CTA and near-zero shares.
3. **H3 Stakes inside 5 s, then a twist.** Hits state why it matters (money, scale, "changed
   forever") before 5 s and re-hook with a "but" beat early (pilot: "But" on screen at 5.0 s,
   "FUTURE OF HOMEBUILDING" label at 2.3 s), then again before 40% of the duration. Test: `beats`,
   `rehooks`, `open_loops`.
4. **H4 Edit pace is table stakes, not the difference.** Hits, baselines and paid posts share about
   the same cuts per 10 s, caption style and SFX density (pilot: 9.6 cuts per 10 s). If true, the
   engine must win on topic and script, and the edit is a template. Test: section 3 rhythm and
   sound variables across groups. This is the hypothesis most likely to contradict Joseph.
5. **H5 Paid posts fail on story, not on craft.** Paid controls keep the edit but put the brand in
   the hook, replace the twist with a feature list, and end on a CTA. Test: `brand_mentions` first
   time, `beats`, `ending`.

Secondary:
- H6 "Business of [celebrity]" works only when the celebrity is at a news peak and the video
  reveals a money mechanism (Messi vs Neymar comparison).
- H7 Picture is b-roll first: hits have a low talking-head share; the talking-head, animated style
  Joseph describes belongs to the Instagram education line. Test: `talking_head_share`, `scene_type_sequence`.
- H8 The headline number is held back as the payoff (after 80%) and the ending is a hard stop or
  opinion, not a CTA. Pilot: "$25 per square foot" at 45 s (75%), "$99,000" at 51 s (84%).
- H9 Every sentence gets a new picture: visual change at least once per 1.5 s through the whole video.
- H10 Repost outcomes are distribution luck: identical files with a 50x view gap (Terafab pair).

Verdict words for the synthesis: `supported` (holds in at least 5 of 7 hits and fails in most
baselines or controls), `mixed`, `rejected`. Always give the counts.

## 5. Risks and when to escalate to the planner

| Risk | What to do |
|---|---|
| **Pilot quality.** The 3D-home pilot ran with no VLM and no speech model: confidence 0.417, 60 open questions, empty narrative, no transcript. It labels the voice "TTS, female-leaning" and the footage "83% AI-generated", both almost surely wrong | Gate: before the fan-out, re-run the pilot with speech installed and do the `rea-video review` pass. Fan out only when the pilot has a transcript, a story role per shot and a checked `made` label. Escalate if this cannot be done |
| **Two content lines.** Joseph describes a talking-head style with animated scenes and a "comment the word" end card (Instagram, "270,000 followers in under 9 months"). The TikTok hits are b-roll news stories from 2023 to 2025 | Do not force the 17 types onto b-roll stories. Record `none` and report the fit rate per video. Escalate if fewer than half the shots of the TikTok hits fit any type: the playbook then needs two formats |
| **Findings contradict Joseph.** Example: pace and scene types are equal in hits and baselines (H4) | Escalate with the per-video numbers. Joseph's claims are a source, not ground truth |
| **Paid label is an inference** | Write "likely boosted" everywhere. Escalate if a paid control shows real engagement on another platform |
| **Repost pair is the same file** | Record it, dissect once, replace the baseline slot from the reserves. No escalation needed |
| **Survivorship and small n** | Never claim a cause from the 14. A trait counts only if it separates hits from baselines and controls. Use section 4.1 style tests on all 582 posts where a variable can be read from captions |
| **Era and follower growth.** 2022 posts had a small audience; 2026 medians include a much larger one | Compare inside an era. The 2022 FTX posts are excluded from the set for this reason |
| **Share counts for old posts** keep growing; recent posts are still young | Skip posts under 14 days; note the catalogue date (2026-11-29) on every table |
| **Missing Shorts metrics** | A Short with no TikTok twin stays unclassified. Escalate only if an Instagram or Shorts pick depends on it |
| **Tool disagreement.** `sound.md` lists 2 SFX, `packaging/timeline.json` lists 5; OCR text is clipped ("HO", "itruvius") | Spot-check SFX by ear on two videos and read text from frames before using counts. Escalate if counts differ by more than 2x after the re-run |
| **Copyright** | Media stays local and gitignored. Findings describe structure; they do not copy scripts in full |

Escalate at once, do not wait for synthesis, when: the pilot gate fails; a hypothesis in 4.2 is
rejected by the first five breakdowns; the Instagram data shows a different top format from TikTok;
or two agents classify the same video differently on `hook_type` or `beats`.
