# Stage 2 of 5: Scout — reference apps and creator workflow (gap report)

Author: Scout. Date: 2026-11-28. Mode: brownfield. Issue MAD-34 (parent MAD-32).
Read once: `SCOPE.md`, `PLAN.md` (§5, §8.3 to §8.5, §9, §10, §12, §13), `research/03-landscape.md` (all), Rick's `team-pass/01-essence.md`, `team-pass/constraints.md`. Not repeated: the six videos, nine channels and tool licences already in `research/`.
Labels: FACT (source) = I opened it or ran it. SECONDARY = from a search summary or blog, not a first-party page. ASSUMPTION = my reading. DECISION = only Devin decides.
Paths: W = `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass`. P = `W/plans/social-studio-mobile`. S = `P/team-pass/scout`. Customer quotes, links and dates: `S/voice.md`. Raw pulls: `S/raw/`.

## 0. What I could and could not do

- Done: App Store listings and the latest 250 reviews for 9 apps (iTunes public API, 2026-11-28); official pricing pages for Captions, OpusClip, Descript and Postiz (fetched with curl, `S/raw/page_*.html`); Descript changelog; GitHub repo data with `gh`; Hacker News (179 rows).
- Not done: I did not install or run any app, sign up, or film a clip. So "onboarding" below is NOT OBSERVED for every product; I give only what the store listing says. Reddit, X, TikTok, Instagram, Threads, LinkedIn and Bluesky are not searched (blocked or no key). Full list: `S/voice.md` "Not searched".
- Sample bias: App Store reviewers are the angriest or happiest users. Read counts as "this happens", never "this share of users".

## 1. What exists (the plan's research, checked 2026-11-28)

| Claim or content in `research/` | Result | Command or file |
|---|---|---|
| `03-landscape.md` §2: parity targets for CapCut and Edits are "indicative only"; CapCut's official page returned 404; "Not found: whether Edits can schedule posts" | TRUE. Edits' App Store listing says "share to any platform" and lists no scheduler. A reviewer exports "straight to instagram". | `S/raw/appstore-lookup.json` (id 6738967378); `S/voice.md` §1.5 |
| `03-landscape.md` §2.2: CapCut "silence/filler removal… one blog puts it behind Pro. CONFLICT between sources" | STILL OPEN. CapCut's own App Store listing (v20.3.0) does not list silence or filler removal; it lists "auto-editing tools". I found no first-party page that settles it. | `S/raw/appstore-lookup.json` (id 1500855883) |
| `03-landscape.md` line 280: "use auto-editor (Unlicense) logic for silence cuts" | Risky as a default. Users of Edits and Captions report loudness-based silence cutting failing or cutting words (§3, gap 1). | `S/voice.md` §1.2 |
| Plan names Postiz as "Cut" (§8.5) | TRUE and supported. Postiz's own open issues in Nov 2026 are mostly about getting platform apps approved (TikTok, Instagram, LinkedIn). | `S/raw/postiz-issues-2026-11-28.json` |
| Research has no per-app teardown of the loop and no dated creator quotes | TRUE. This file and `voice.md` are that fill. | `grep -ci "capcut\|opusclip\|opus clip" research/01-videos.md research/02-channels.md research/05-growth-and-hooks.md` = 0, 0, 0 |

New facts the plan does not hold:

- FACT: Descript has no first-party iPhone app. The App Store entry "Descript AI - Video Editor" (id 6829472454) is sold by an individual (seller "Kira Hryb", released 2026-11-06, 3 ratings), and a reviewer writes "This isn’t the official Descript app" (2026-11-12). The brief lists Descript as an iPhone reference; I use its web and desktop product only.
- FACT: BIGVU (id 1124958568, 36,676 ratings, 4.73) is the largest phone teleprompter app. Not in the plan's research at all.
- FACT: `LochlanMacQueen/auto-edit` (GitHub, created 2026-09-25, last push 2026-09-27, 11 stars) is the closest public copy of this plan's loop: raw iPhone takes in, an agent cuts, a review gate, then posting from the phone. Licence: GitHub says Apache-2.0, its README says GPL-3.0 (CONFLICT; SCOPE allows both). Its `speech_spans` tool flags dead space, breaths, Whisper hallucinations and false starts using a per-span transcript. Not in `research/03-landscape.md`. Source: `S/raw/gh-auto-edit-readme.txt`.
- FACT: SCOPE's other three named repos exist and are current: OpenChatCut (AGPL-3.0, 3,387 stars, pushed 2026-11-12), VoiceStudio (`debpalash/VoiceStudio`, AGPL-3.0, 119,649 stars, pushed 2026-11-28), palmier-pro (GPL-3.0, 14,817 stars, pushed 2026-11-26). `gh search repos`. Rick asked me to check them; I only confirmed they exist and their licences. I did not read their code.

## 2. Reference products (8)

### 2.1 The loop at a glance

Cells are what the store listing, the vendor's page or reviewers show. "–" means not listed. Nothing here is from running the app.

| Product (iPhone unless noted) | Film (camera, teleprompter) | First cut by itself | Fix by thumb | Post | Learns from your fixes |
|---|---|---|---|---|---|
| CapCut | Camera not in listing | "auto-editing tools", templates | Full timeline; lost-work and freezes reported | Share sheet | – (templates, hand-made) |
| Instagram Edits | Capture up to 10 min | Auto captions; "cut silence" (fails, per reviewer) | Multi-track timeline | Direct to Instagram or camera roll; no scheduler listed | – |
| Captions (Mirage) | In-app AI Teleprompter | "AI Edit" chat editor | Chat first; reviewers want drag/trim | Export gated by plan | – (AI Edit styles, hand-picked) |
| OpusClip | Record or drop a long video | Auto-clip with "Virality Score"; filler and silence removal (Starter) | Captions editable; "ONE WORD at a time" | One tap to YouTube, TikTok, Reels; scheduler on Pro | – (1 brand kit) |
| Descript (web/desktop only) | Record or import | Text edit; Remove Filler Words | Edit the transcript like a document | – | – (Brand Studio, Business plan) |
| BIGVU | Teleprompter is the product | Auto captions | Basic; "sub par to CapCut" | Live stream to Facebook | – |
| VN | Teleprompter listed | Auto captions; filler and silent-part removal; AutoCut to a template | Multi-track timeline | Share sheet | – (custom templates) |
| Postiz (web, self-host) | – | – | – | Schedules to 28 to 34 platforms | – |

FACT/ASSUMPTION: **none of the eight claims to learn from the user's own edits.** FACT = no listing or pricing page I read says so. ASSUMPTION = absence of a claim is not proof; a closed feature could exist.

### 2.2 CapCut (ByteDance) — the default everyone leaves and returns to

- Positioning: "an all-in-one video editing solution… essential editing features, creative effects, AI tools, filters, stickers, fonts, and a wide range of video templates" (listing). FACT.
- Pricing: free tier; Pro. SECONDARY (search summary, citing the US App Store as of 2026-11-13): Pro $19.99 a month or $179.99 a year, Standard $9.99 a month. The listing says "Export videos in up to 4K at 60 fps with no watermarks" and "Get monthly AI credits" under the paid block. CapCut's pricing page is JavaScript and gave no usable text. Prices CONFLICT across blogs.
- Features that touch the loop: trim, split, merge, templates, auto-editing, AI credits. FACT (listing).
- Onboarding: NOT OBSERVED.
- Last release: 2026-11-24, v20.3.0 (App Store `currentVersionReleaseDate`; not a changelog page). FACT. 1,128,373 ratings, 4.60.
- Praise: "Used to do all my editing on my phone, even long form content" (2026-11-20); desktop "incredible".
- Complaints (latest 250 reviews, 2026-11-19 to 2026-11-27): paywall creep ("90% of them are locked", 2026-11-24); credits burned on failed generations (5,000 credits, 2026-11-25); lost progress on save (2026-11-25); captions shift after a cut (2026-11-22); footage used for AI training (2026-11-26).
- Take: its pain is trust. Free, no watermark, no credits, footage stays on device is a real contrast. Do not copy templates.

### 2.3 Instagram Edits (Meta)

- Positioning: "a free video editor that makes it easy for creators to turn their ideas into videos, right on their phone" (listing). FACT.
- Pricing: free; "Export your videos in 4K with no watermark". FACT.
- Features: capture clips up to 10 minutes; auto captions with styles; multi-track timeline; share to any platform. FACT (listing). Beat markers and AI tools (2026-06, `research/03-landscape.md`).
- Onboarding: NOT OBSERVED.
- Last release: 2026-11-23, v457.0 (App Store). 108,726 ratings, 4.79.
- Praise: "better than Instagram for editing" and "comparable to Capcut" (2026-10-25); one user "switched from CapCut to Edits" (2026-10-20).
- Complaints: "cut silence" "almost always fails to pick up the gaps" (2026-11-20); text overlays vanish on export (2026-10-23, 2026-11-10, 2026-11-22); landscape clip exported as vertical (2026-11-06); "Lost my project" (2026-10-09); captions stop mid-video (2026-11-21).
- Take: the nearest free rival to the plan's Touch-up. Its failures are all in the cut and caption hand-off, which is the part the plan puts on the Mac. SCOPE allows learning from it by REA.

### 2.4 Captions (Mirage)

- Positioning: "an AI video generator and video editor that makes it easy to go from idea to ready-to-share content" (listing). FACT.
- Pricing: official page 2026-11-28, "iOS plans only": Free; Max $24.99/mo with 500 credits and 2 seats; Frontier $69.99, $139.99, $279.99 a month (1,400 / 2,800 / 5,600 credits). FACT. The page's comparison table lists Teleprompter, Trim, Zoom and captions in 100+ languages under "Traditional video editing" for the Free, Max and Frontier columns (tick marks are not in the page text, so which tiers get them is not certain). No $9.99 "Basic" tier is on the page now; July-2026 search summaries list one. CONFLICT (reviewers on 2026-11-12 were still quoted $9.99).
- Features: AI Teleprompter, chat-based editor ("Edit like you text"), AI Edit, B-roll, captions in 91+ languages (listing). FACT.
- Onboarding: NOT OBSERVED. A reviewer says there is "no help guide" (2026-10-26).
- Last release: 2026-11-25, v13.45.0 (App Store). 39,452 ratings, 4.74.
- Praise: "auto trim, auto captions, and dope templates" (2026-10-19); the teleprompter shoot felt "magical" (2026-06-16).
- Complaints: credits burn on failures and on every re-edit (2026-06-21, 2026-11-11); "AI chat" loop is worse than dragging a clip edge (2026-09-28); pause removal "cut words instead" (2026-06-16); export paywall found after the work is done (2026-11-12); billing and cancel anger is the biggest theme (56 of the latest 250 mention cancel, charge, refund, billing or scam; regex count).
- Take: this is the direct competitor to the whole loop and it is built on chat plus credits. The plan's "tap a word, drag an edge, no credits" is the opposite bet, and a reviewer asks for exactly that.

### 2.5 OpusClip

- Positioning: "the #1 AI video clipping tool that fits an entire editing studio in your pocket" (listing). FACT. Long video in, short clips out.
- Pricing: official page 2026-11-28: Free $0 (60 credits, watermark); Starter $15/mo (150 credits, "Filler & silence removal", auto post to YouTube Shorts, TikTok, Reels); Pro $29/mo or $14.50/mo billed $174 a year (300 credits, social scheduler, 6 social accounts). FACT.
- Features: auto-clip and caption, Virality Score, brand kit, "Publish in one tap" (listing). FACT.
- Onboarding: NOT OBSERVED.
- Last release: 2026-11-22, v1.4.5 (App Store). 10,742 ratings, 4.85.
- Praise: "Quick and simple. Easy learning curve. Going to buy the full yearly version" (2026-06-28).
- Complaints: phone app lacks the website's scheduler (2026-10-09); "edit ONE WORD at a time" (2026-08-05); billing shown $35 vs $15 (2026-08-29); watermark removal paid, output blank (2026-07-12).
- Take: it solves "long video → clips", not Devin's "film once to a script". Its Virality Score is the stand-in SCOPE already names. No new need.

### 2.6 Descript (web and desktop; no first-party iPhone app)

- Positioning: "Edit video and audio the way you edit a document" (the lookalike's listing copies that line; the vendor's pages use "text-based editing"). FACT.
- Pricing: official page 2026-11-28: Free; Hobbyist $16/mo billed yearly or $24 monthly (10 media hours, 400 AI credits, "Remove Filler Words"); Creator $24 or $35 (30 hours, 4K); Business $50 or $65. FACT. (A search summary agreed.)
- Features: transcript edit, filler-word removal, captions, "Underlord" AI co-editor (pricing page). FACT.
- Onboarding: NOT OBSERVED.
- Last changelog: 2026-11-06 ("Release roundup", `descript.com/changelog`). FACT.
- Praise/complaints: no real iPhone users exist to quote. The lookalike's reviews (2026-11-12 to 2026-11-23) are about the lookalike: crashes, "lost hours of editing progress three times this week", 2-second tap delay, 50% transcript accuracy for accents.
- Take: the only strong "edit the words, the video follows" model. The plan already has this (tap a word to cut it). Do not list it as an iPhone competitor.

### 2.7 BIGVU

- Positioning: "the fastest and easiest way to create authentic and captivating videos"; "a TV studio pro in your pocket" (listing). Teleprompter first. FACT.
- Pricing: "The App is free and Premium features require a subscription" (listing). Not fetched. Reviewers state $140 (2026-10-22), $100 for a week (2026-02-24) and "$60-100" (2025-10-29). SECONDARY.
- Features: scrolling teleprompter with speed control, AI eye-contact fix, manual exposure, audio monitor, automatic captions with themes (listing). FACT.
- Onboarding: NOT OBSERVED.
- Last release: 2026-11-25, v2.92.0 (App Store). 36,676 ratings, 4.73.
- Praise: "Just copy and paste your script in, hit record and start reading" (2026-04-17); a user who writes the script with ChatGPT and records "small 30 second takes" (2026-08-24) is Devin's flow.
- Complaints: script jumps ahead and cannot back up, "hours to record a five minute script" (2026-05-01); speed control ignored (2026-04-05); freezes past 5 minutes (2026-05-07); editing the script crashes (2026-01-27); subtitles break audio sync (2026-01-29); no offline use (2025-09-21); watermark and "AI slop" (2025-10-29, 2026-03-23).
- Take: users already do script → short takes → captions. They leave over crashes and lost takes, not missing features. The plan's "one line at a time, tap to move on" avoids the speed bug by design.

### 2.8 VN (Ubiquiti Labs)

- Positioning: "Professional Video and Photo Editing — Free with No Watermark" (listing). FACT.
- Pricing: free; an optional Pro subscription, no price fetched. A reviewer says Pro bought on phone is not recognised on desktop (2026-11-08).
- Features: auto captions that "detect and remove filler words and silent segments", Teleprompter, AutoCut to a beat template, custom templates (listing). FACT.
- Onboarding: NOT OBSERVED.
- Last release: 2026-11-24, v2.26.1 (App Store). 326,919 ratings, 4.76.
- Praise: the strongest "switched from CapCut" evidence in the sample (11 of the latest 250 compare VN with CapCut by name, 2026-09-06 to 2026-11-23; the quotes in `voice.md` §2 are the clear switchers), mainly for price and "doesn’t try to push buying the subscription all in your face".
- Complaints: "unedit the video back to the previous version" when leaving the editor (2026-10-06); slow project open (2026-09-23); subtitles turned paid and a paid user got none (2026-10-27, review in Russian); desync after an update (2026-09-30).
- Take: the closest feature set to the plan on one phone with no AI chat: teleprompter, captions, silence cut in one free app. Worth a hands-on look in phase 0 (Devin, 15 min).

### 2.9 Postiz (open source scheduler)

- Positioning: "Agentic social media scheduler (cloud / open-source)"; every plan includes the MCP server, CLI and API (pricing page). FACT.
- Pricing: official page 2026-11-28: Standard $29/mo (5 channels), Team $39, Pro $49, Ultimate $99; yearly about 20% less; 7-day free trial; self-host free (AGPL-3.0). FACT.
- Features: schedule to 28 to 34 platforms; calendar; MCP. `research/03-landscape.md` already covers it.
- Last release: v2.26.0, 2026-11-13; last push 2026-11-27; 42,581 stars; 129 open issues. FACT (`gh repo view`, `gh issue list`).
- Praise (HN): "completely open source… you have to spend a lot of time configuring API keys for, but then it just works" (2026-03-23).
- Complaints: "the hassle of creating "apps" for the platforms" and X API cost (2025-07-15); open issues are token and approval failures (TikTok `video.list` 2026-11-06, Instagram with new Meta apps 2026-10-29, LinkedIn Page 2026-11-09).
- Take: confirms the plan's cut of real posting. Getting platform approval is the cost, not the scheduling. Keep it as "later".

### 2.10 Seen but not counted (outside the 8)

- Buffer (id 490474324, last release 2026-11-24): scheduler users are angry about removed calendar view and scheduler button (2026-08-15, 2026-11-05). One asks for a default post action (2026-08-17), the nearest thing to "learn my defaults". See `voice.md` §1.6.
- Vizard (id 6748490660): clips from long video, "Silence Removal for Tighter Cuts" free in the listing; 24 reviews only.
- Submagic: last30days returned only tutorials; nothing to add.
- `auto-edit` (GitHub): see §1. Not a product users review.

## 3. Gaps, ranked

1. **The plan does not say how pauses are found, and the two nearest products fail at it.** FACT: PLAN §8.4 lets Devin "tap a word to cut it"; PLAN line 277 refuses cuts inside words; the draft in §5 is "take choice by score, cut list". No sentence says the draft removes pauses and filler. Edits' "cut silence" "keeps throwing error saying no gaps were found" (2026-11-20) and Captions "cut words instead" (2026-06-16, 2026-10-07). ASSUMPTION: both are loudness-based. The plan's engine already has word times from alignment. Pauses found from word gaps cannot cut a word.
2. **No test that work survives a crash or a bad save.** FACT: four of the 8 (CapCut, Edits, VN, and the Descript lookalike) have a clear "lost my project" or "progress is lost" review inside the last 3 months (`voice.md` §1.4); BIGVU users report freezes and crashes while recording. PLAN §6.2 keeps an `ops.jsonl` per edit, but no phase "Done when" kills the app mid-edit.
3. **Teleprompter acceptance is only "take counter per line".** FACT: the three most repeated BIGVU faults are script jumps with no way back, speed control that ignores taps, and freezes on takes over 5 minutes (`voice.md` §1.1). None is a v1 test in §10.
4. **The "learn from fixes" claim has no user voice behind it.** FACT: no review in 9 sets asks for it (`voice.md` §1.6). The nearest are a default post action (Buffer) and fonts that change per text (CapCut). ASSUMPTION: this is novelty, so the plan's own proof (Devin's real fixes; Rick's phase-0 rating sheet) is the only evidence that will exist.
5. **A competitor copy exists and the plan does not know it.** `auto-edit` (§1). It has no teleprompter and no learning, and it posts for real, so it does not threaten the bet. Its `speech_spans` method is worth reading.
6. **Price is the loudest theme in every review set; the plan is free by SCOPE.** Not a gap in the plan. A line for the demo: no watermark, no credits, nothing leaves the two devices. CapCut users complain about AI training on their footage (2026-11-26).

## 4. Fill: exact changes for the plan (Matt applies; I edit nothing outside `team-pass/scout/`)

| # | Where | Change X to Y |
|---|---|---|
| 1 | PLAN §8.4 v1 row 1, after "Tap a word to cut it." | Add: "A line above the strip says "Cut 4 pauses, 2 fillers" and opens the list; each item has a restore tap. Pauses are gaps between aligned word times above the pad, never found by loudness." |
| 2 | PLAN line 190 (Draft row), cell "take choice by score, cut list, caption layout" | Change to: "take choice by score, cut list (pauses from word gaps, fillers from the engine's `TIGHT` set), caption layout". `TIGHT` per `01-essence.md` §2. |
| 3 | `research/03-landscape.md` line 280 (Matt may note it in PLAN §12; I do not edit `research/`) | Change "use auto-editor (Unlicense) logic for silence cuts" to "use aligned word gaps first; run auto-editor's loudness cut only as a cross-check". |
| 4 | PLAN §10 phase 2 "Done when" | Add: "Force-quit the app during a thumb edit, relaunch: the timeline, the undo stack and the playhead are the same." |
| 5 | PLAN §8.3 Film, v1 row 1 | Add: "Each line and take is written to disk before the next line shows. One tap goes back a line. A 6-minute take records and plays back." |
| 6 | PLAN §10 phase 1 "Done when" | Add: "A 6-minute take with the teleprompter on does not drop frames or freeze (BIGVU reviewers report both)." |
| 7 | PLAN §13 "In v1" table | Add a row: "Pauses from word gaps, with a list and restore | Edits and Captions reviews, `team-pass/scout/voice.md` §1.2 | Touch-up, phase 2". |
| 8 | PLAN §12 table | Add a row: "auto-edit (LochlanMacQueen) | Read `speech_spans` for false starts and Whisper hallucination checks | GPL-3.0 in README, Apache-2.0 in GitHub metadata | SCOPE allows both; list in `THIRD_PARTY.md`". |

## 5. Where my findings contradict the plan or the brief

| # | Claim | What I found | Action |
|---|---|---|---|
| 1 | Brief: Descript is an example iPhone reference | No first-party iPhone app (§1). | Use the web/desktop product only; no change to PLAN. |
| 2 | `research/03-landscape.md` §2.2: CapCut silence removal may be Pro-only | Unresolved; CapCut's listing is silent. | Do not treat CapCut as a silence-cut benchmark. |
| 3 | `research/03-landscape.md` line 280: silence cuts by auto-editor logic | Loudness cuts fail for users of Edits and Captions. | Change #3 above. |
| 4 | Captions pricing: search summaries list a $9.99 Basic tier | Official page lists Free, Max $24.99 and Frontier tiers only. | Quote only the official page. |
| 5 | CapCut price: blogs disagree | No first-party price page text. | Marked SECONDARY; do not use the figures in a decision. |
| 6 | Captions' comparison table seems to list the teleprompter for Free; a reviewer found export paid-only | Probably not a conflict: the tool may be free and the export gated. Not verified (tick marks absent). | None. |

## 6. Ideas (at most 5)

| # | Idea | Evidence | Cost | Scope |
|---|---|---|---|---|
| 1 | **Find pauses from aligned word gaps and show the list with restore.** Say "Cut 4 pauses, 2 fillers" at the top of Touch-up. Covers the failure users of Edits and Captions report. | Edits (shata122, 2026-11-20), Captions (Ruby Christine 2026-06-16; T K-L 2026-10-07); `voice.md` §1.2. Rick's idea 3 ("What you fixed" strip) shares the same list. | About 0.5 day on top of the cut list; the word times already exist. | In scope now |
| 2 | **Crash and save test for edits.** Force-quit mid-edit, relaunch, same state. | Four of 8 products have clear lost-work reviews in the last 3 months (CapCut 2026-11-25, Edits 2026-10-09, VN 2026-10-06, Descript lookalike 2026-11-13); `voice.md` §1.4. | About 0.25 day: one test in phase 2. | In scope now |
| 3 | **Teleprompter test list from BIGVU's faults.** Back one line; speed that holds; a 6-minute take; text saved before it shows. | Kallen1890 2026-05-01, Ahma Nerd 2026-04-05, THUNDERTANK 2026-05-07; `voice.md` §1.1. | About 0.5 day of tests in phase 1. | In scope now |
| 4 | **Read auto-edit's `speech_spans`** for false starts, breaths and Whisper hallucinations in silent gaps. A caption of a word nobody said is a worse failure than a missed cut. | `S/raw/gh-auto-edit-readme.txt`; plan risk 3 and 8 cover caption timing, not invented words. | About 2 hours to read; code copy is allowed by SCOPE. | In scope now (read only) |
| 5 | **Learn non-cut defaults too:** post-now vs schedule, caption style. Start with caption style, since users see fonts change per text. | Buffer "Cams aree" 2026-08-17; CapCut "Maryem. BA26" 2026-11-25; `voice.md` §1.6. | About 1 day after phase 5 shows cut fixes cluster. | Later |

## 7. Questions for Devin (answer to Matt's owner sheet; work continues on the assumption shown)

1. Should the first cut remove pauses and fillers by default, shown as a list you can restore in one tap? Assumption: yes. Edits and Captions users complain when this tool fails or cuts words.
2. Will you give 15 minutes to film the same 30-second script in VN, Captions and Edits, so we can time their first cut against our 60 seconds? Assumption: no, so this file is listings, reviews and pricing pages only.
3. Reddit, X and TikTok could not be searched without a paid key or a login. Do you want a small paste of threads from you, or is App Store plus Hacker News enough? Assumption: enough.

## 8. Second opinion

Not run. The Neon pass was optional and I judged the evidence tables here to be checkable without it. If Matt wants one, the questions to ask are gaps 1 and 4.
