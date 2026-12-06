# Kallaway short-form playbook

Written 2026-11-29. It covers two formats:

- **Format 1**: split-screen news, tech and business stories with Kallaway on camera (TikTok, YouTube Shorts, @kallaway on Instagram).
- **Format 2**: education reels with motion graphics and a "comment KEYWORD" call to action (@kallawaymarketing on Instagram).

## 0. How to read this file

### Evidence grades

- **CATALOGUE**: tested on a full account catalogue with a script. The line gives n and the test.
- **DISSECTION**: seen in the 18 dissected videos (17 distinct edits, because the Terafab repost is the same file). The line names the videos. It is a description, not a statistic.
- **CREATOR**: a claim Kallaway or Joseph makes. It is not evidence until a CATALOGUE or DISSECTION line backs it.
- **EXPLORATORY**: a label added to a CATALOGUE line when the word list or pattern was written after reading the top posts and was not held out. Every word and topic test in S2 and every first-line test in S4 carries it. Read these lines as leads to test, not as proof.

### Sources and scripts

Run every script from `marketing-engine/research/kallaway`.

| Tag | File | Command |
|---|---|---|
| S1 | `scripts/classify_catalogue.py` | `python3 scripts/classify_catalogue.py` |
| S2 | `scripts/title_tests.py` | `python3 scripts/title_tests.py` |
| S3 | `scripts/repost_and_twin_spread.py` | `python3 scripts/repost_and_twin_spread.py` |
| S4 | `scripts/format2_catalogue.py` | `python3 scripts/format2_catalogue.py` |
| S5 | `scripts/dissection_ranges.py` | `python3 scripts/dissection_ranges.py` |
| S6 | `scripts/format2_palette_background.py` | `uv run --with pillow --with numpy python scripts/format2_palette_background.py` |
| TT | `accounts/tiktok-ranked.csv` (633 rows) | read by S1, S2, S3 |
| IG | `accounts/instagram.csv` (@kallaway) | read by S2 |
| YT | `accounts/yt-shorts-ranked.csv` | read by S2, S3 |
| IGM | `accounts/instagram-kallawaymarketing.csv` (155 rows) | read by S4, S3 |
| A:NAME | `breakdowns/<id>/ANALYSIS.md` of the video with that alias | read by S5 |
| KM | `findings/kallaway-method.md` | Kallaway's own claims |
| JN | `sources/joseph-notes.md` | Joseph's claims |

All scripts use the Python standard library except S6. They print to the terminal and write no files. Permutation tests use 5,000 shuffles with seed 7 on the median of log10 views. S2 and S4 print the size of their test family on the last line. "Shuffled inside each month" means the labels move only between posts of the same calendar month, so a time trend cannot produce the result.

`scripts/compile_variables.py` rebuilds `findings/variables.csv` (18 rows, 44 columns). Its TikTok `x_median` is now views divided by the organic median of the era (`x_median_basis` says so; `x_all_median` keeps the old all-post value). It also stores `full_frame_face_share` and `host_visible_share` apart. `talking_head_share` is kept as the reviewers wrote it and mixes both meanings, so do not compare it across videos.

### Video aliases

| Alias | Id | Group | Key result |
|---|---|---|---|
| MESSI | 7243957380323478830 | format 1 organic hit | 500.0x era median, share rate 0.68% (S1) |
| SOUTHPARK | 7259928144126283050 | format 1 organic hit | 322.0x, share rate 1.26% (S1) |
| HOME3D | 7428977458147249450 | format 1 organic hit | 301.5x, share rate 0.76% (S1) |
| IRONMAN | 7420442236481047850 | format 1 organic hit | 252.6x, share rate 0.60% (S1) |
| BRAIN | 7513943703199681823 | format 1 organic hit | 56.7x, share rate 1.63% (S1) |
| NOLAN | R1bn__sNAaM (YouTube Short); TikTok twin 7262156987398409514 | format 1 organic hit | Short 8.6M; twin 211.9x, share rate 0.23% (S1) |
| TERA-1 | 7676104609177423134 | repost pair, original | 2.3M views, 67.3x, share rate 0.68% (S1) |
| TERA-2 | 7698366238614932766 | repost pair, repost | 39.9k views, 1.2x, share rate 0.47% (S1) |
| NEYMAR | cvR3mWP-4z0 (YouTube Short); TikTok twin 7269958541543279918 | platform split | Short 1.2M (500x Shorts median); twin 43.3k, 1.8x (S3). The twin is an 81 s cut and the Short is 57.1 s, so this is a title match, not the same edit (A:NEYMAR) |
| CHATGPT | 7686279705795841310 | format 1 baseline | 89.5k views, 2.6x, share rate 0.87% (S1) |
| SAT | 7695757032971914527 | format 1 baseline | 34.0k views, 1.0x, share rate 0.53% (S1) |
| P-OPENAI | 7645299083573267742 | likely boosted control | 43.1M views, 878 shares, share rate 0.0020% (S1) |
| P-GEMINI | 7690630566726618399 | likely boosted control | 15.2M views, 277 shares, share rate 0.0018% (S1) |
| P-AGENT | 7470255441038134571 | likely boosted control | 5.5M views, 205 shares, share rate 0.0037% (S1) |
| HOOKS | De_5mQ0R8PE | format 2 hit | 1.3M views, 29.7x account median, 23.3x its month median (S4) |
| FORMATS | DdEPZQSOsx2 | format 2 hit | 880k views, 20.1x, 20.4x its month median (S4) |
| NOVELTY | Db-zJhiuXP3 | format 2 hit | 434k views, 9.9x, 14.1x its month median (S4) |
| PYRAMID | DdJW4CIOK6H | format 2 baseline | 43.2k views, 1.0x (S4) |

"x" always means views divided by the organic median of the same era (TikTok) or the account median (other catalogues). TikTok eras: A = 2022-09 to 2023-12, B = 2024-01 to 2025-12, C = 2026-01 onward. "Hit" in catalogue tests means 10x or more. Month medians for format 2 are built after later reposts are dropped. TikTok posts under 14 days old on the catalogue date (2026-11-29) are not ranked (`findings/FRAMEWORK.md` lines 66 and 269): 3 rows, which leaves 580 organic posts.

### Limits that apply to every line below

1. **One verified same-edit pair scored 2.3M and 39.9k views.** TERA-1 and TERA-2 are the same edit (SSIM 0.9906 over the frames, identical decoded audio; `breakdowns/7698366238614932766/PAIR-COMPARISON.md`). The caption, hashtags and posting date differ. The gap is 57.6x (S3). This is the only pair whose files were compared. S3 also lists 23 candidate repost pairs matched by caption (median gap 3.8x, range 1.0x to 57.6x). They are not verified as the same edit: one pair differs by 40 s in length. So the data show that reach can differ a lot between two runs. They do not give a cutoff below which a difference means nothing.
2. **Likely-boosted posts are removed first, and "boosted" is an inference.** No row discloses a boost. The rule is views of 300k or more, engagement under 3% and share rate under 0.1%. It marks 32 of 633 TikTok rows (31 ranked, 1 under 14 days old). The 31 hold 205.8M views, 46.4% of all views, with a median share rate of 0.007% (S1). Only 14 of the 32 also match the sponsor caption pattern, and only 2 match a strict disclosure pattern ("#ad", "sponsor", "paid partner"). The rule uses share rate, so "boosted posts have low share rates" is partly true by definition, and removing them raises the share-rate link: Spearman +0.37 without them, +0.19 with them (S2). The 19 "sponsored" rows are also inferred: 2 match the strict pattern, 17 only an @mention or the word "partner".
3. **`cuts_per_10s` is not comparable across formats.** Format 1 cuts are shot changes. Format 2 changes happen inside a shot, as animation.
4. **Format 2 has thin evidence.** Instagram gives no share counts. The picks were ranked on views only. No boost filter was applied when they were picked. There is one baseline (PYRAMID). The account's monthly median rose from 22.1k in May to 130.5k in November 2026 (S4), so later posts look better for a reason that has nothing to do with their content.
5. **Format 2 comment rates measure the offer, not the content.** 152 of 155 reels carry a comment keyword (S4).
6. **TikTok captions are cut at about 72 characters** and the caption is not always the spoken hook (HOME3D caption is a price question; the spoken hook is a statement, A:HOME3D). Caption tests are a proxy for topic and framing.
7. **Instagram (@kallaway) dates are unreliable.** 106 of 478 date steps run backwards against shortcode order (S1, last block). The "[PAID PARTNERSHIP]" tag also sits on story reels that look organic (DBeET9BPKaU, the 3D home, tagged godaddy). So Instagram tests use no era split and are a replication check only.
8. **Tool labels are not truth.** rea-video's "AI video" and "TTS voice" labels were wrong on this creator. The reviewed ANALYSIS.md files are the source.
9. **The word lists are hand-built and were not held out, so every word test is EXPLORATORY.** The object, celebrity and brand lists in `scripts/title_tests.py` were written after reading the catalogue. S2 runs 63 permutation tests; the corrected level for 0.05 is 0.00079. Three pooled results clear it: the object word, the physical tech and science bucket, and personal posts (each p < 0.001). No correction can repair a list that was built after seeing the outcomes. Results with p between 0.003 and 0.05 are leads only ("Scientist(s)", "This company...", creator tools). S4 runs 24 tests; its corrected level is 0.0021. The object regex now needs a word start, so "sports" no longer counts as "ports" and "pioneering" no longer counts as "ring".
10. **Instagram is a second platform, not a second sample.** @kallaway on Instagram carries mostly the same videos as TikTok. Agreement there shows the result is not a TikTok quirk. It does not add independent videos.
11. **Sound-effect counts are unverified** (two tools disagree by up to 2x). Text-event counts come from OCR and are inflated. Likely-boosted control P-GEMINI has cut counts for the top half of the frame only.
12. **Post age and exposure are not controlled.** All counts are end-state counts taken on one day, so an old post had years to collect views and a new one had weeks. Era and month medians remove part of this. They do not remove it all. Format 2 has 10 rows under 30 days old (the youngest is 17 days) (S4).
13. **Dissection beats were coded after the result was known, by reviewers who used the beat names differently.** "Turn" mixes stakes, twists, rehooks and open loops. S5 prints the first beat of each type next to the merged value.

## 1. One-screen summary: what drives results

| # | Driver | What the evidence says | Grade |
|---|---|---|---|
| 1 | **Topic (a ranking signal, not a filter)** | A story about a physical object or a science result is the strongest tested signal. Captions with a physical-object word: median 4.93x against 0.71x for the rest; 38% against 16% reach 10x. The gap is large in era B (8.42x against 0.58x, p < 0.001; shuffled inside each month p = 0.0002). It is smaller in era C (1.39x against 0.61x, p = 0.009; inside each month p = 0.010, which does not clear the corrected level of 0.00079). It is absent in era A (p = 0.330). It repeats on Instagram (3.73x against 0.93x, p < 0.001). 22 posts at 50x or more have no object word, and 3 of the 7 dissected hits do not match it, so it ranks ideas and must not block them. | CATALOGUE, EXPLORATORY, TT organic n=580 (132 with the word), IG n=428, permutation test, S2 |
| 2 | **Topics that scored low on the story account** | Creator tools and how-to: median 0.53x, 15% hits, p = 0.025 (era A 4.48x, era B 0.47x, era C 0.45x). Personal or mindset posts: 0.08x, p < 0.001. Question captions are not in this row: they reach 10x as often as the rest (11 of 53 against 109 of 527, both 21%), and none exist in era C. | CATALOGUE, EXPLORATORY, TT organic, n=91, n=21, n=53, S2 |
| 3 | **Reach varies between runs of the same story** | One verified same-edit pair (Terafab) differs by 57.6x. 23 candidate repost pairs, matched by caption, differ by a median of 3.8x (range 1.0x to 57.6x). Where the first post was a hit (10x or more, 12 pairs), the repost got a median 0.24 of the first run and still a median 10.8x the era median, with a range of 1.1x to 35.1x. The creator chose which posts to repeat, and the counts were taken at different post ages, so this is a range of outcomes, not a forecast. | CATALOGUE, 1 verified pair and 23 candidate pairs from 43 videos, S3 |
| 4 | **Share rate and like rate go with views; comment rate does not** | Spearman with era-normalised views: share rate +0.37, like rate +0.52, comment rate -0.30 (with raw views: +0.40, +0.54, -0.27). Posts with a share rate of 1.0% or more: 35% reach 10x. Below 0.3%: 8%. These are end-state rates among the people each post reached. They describe posts. They cannot say why one post missed: 35 of 120 hits sit below the median share rate. | CATALOGUE, TT organic n=580, S2 |
| 5 | **Edit pace is the same in hits, baselines and likely-boosted posts** | Cuts per 10 s: hits 6.30 to 10.50, not-hits 7.18 to 8.90, likely boosted 7.25 to 7.84 (two with full-frame counts). Median shot 0.90 to 1.25 s in every organic format-1 video. | DISSECTION, 13 format-1 edits, S5 |
| 6 | **Length shows no trend above 45 s** | Spearman of duration with views: +0.11 for all posts, +0.03 for posts of 45 s or more (n=525). Posts under 30 s: 0 of 10 reach 10x, which still allows a true hit rate of up to 26% (one-sided 95% bound). Posts of 30 to 45 s: 6 of 45 reach 10x. The middle 80% of hits run 48 to 93 s. So 45 to 95 s is his habit and a safe production default, not a proven cutoff. | CATALOGUE, TT organic n=580, S2 |
| 7 | **Format 2: a superlative promise in the first line (a test variant)** | "So good it is impossible to skip", "addicted to": median 3.14x against 0.89x; 6 of the 13 posts at 5x or more. With views divided by the month median and reposts collapsed to the first post: n=12, 3.83x against 1.00x, p = 0.0008; shuffled inside each month p = 0.0014. The result depends on the denominator: with month medians built from all rows (before the repost drop) it is 3.46x against 0.97x, and inside each month p = 0.0050, which does not clear S4's corrected level of 0.0021. The pattern was written after reading the top posts, 12 posts is a small family of ideas, and the 880k hit FORMATS does not match it. | CATALOGUE, EXPLORATORY, IGM n=151 (16 with the pattern) and n=143 with controls, permutation test, S4 |
| 8 | **Format 2 look does not separate hit from baseline** | Layout, text style, palette, background, face share and scene pace are the same in three hits and the baseline. | DISSECTION, HOOKS, FORMATS, NOVELTY, PYRAMID, S5, S6 |

In one sentence: rank topics by the object and science signal, use the craft ranges as review prompts, post, and learn from planned comparisons across several independent ideas, because one post's view count is mostly noise. Judge format 1 on reach, with share rate as a second signal. Judge format 2 on keyword delivery, opt-ins and qualified leads.

What this summary cannot say: it cannot say what makes a topic good beyond the object and science proxy, and it cannot rank script moves, because the dissection set is 17 edits.

## 2. Verdicts on H1 to H10

Verdict words: **supported**, **refuted**, **untestable here**. Each hypothesis is split into sub-claims. Hypothesis text is from `findings/FRAMEWORK.md` section 4.2. Where it says "paid posts" it means the likely-boosted class of limit 2, which is inferred.

### H1 Concrete-object hook

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 1a. Stories about a physical thing outperform. | **supported** | CATALOGUE, EXPLORATORY, TT organic n=580, S2: object word n=132, median 4.93x against 0.71x, hits 38% against 16%, p < 0.001. By era: A n=25, 1.84x, p = 0.330; B n=68, 8.42x against 0.58x, p < 0.001 (inside each month p = 0.0002); C n=39, 1.39x against 0.61x, p = 0.009 (inside each month p = 0.010). Inside the "This/These" template: object word n=69 median 4.24x, no object word n=112 median 0.79x, p < 0.001. Instagram n=428: 3.73x against 0.93x, p < 0.001. YouTube Shorts n=315: 1.35x, p = 0.070, not confirmed there (paid not removed). Counterexamples: 22 posts at 50x or more have no object word (MESSI 500x; SOUTHPARK 322x; 7252026667424697642 267x; 7223940137816804654 250x; 7211519206205033771 246x). Of the 7 dissected hits, 4 match the word list (HOME3D, IRONMAN, BRAIN, TERA-1) and 3 do not (MESSI, SOUTHPARK, the NOLAN twin). 35 of 132 object-word posts sit below their era median. The word list was written after reading the top posts and needs a held-out check (section 8). |
| 1b. Hits show the subject inside 1 s. | **supported** | DISSECTION, 6 of 7 hits. "Subject" means the named thing or person of the story, shown in the b-roll. In frame 1: HOME3D (printed wall), IRONMAN (helmet), BRAIN (pink dish), TERA-1 (Musk on stage; building at 0.5 s). Inside 1 s: NOLAN (desert at 0.3 s, fireball at 0.9 s) and MESSI (full-frame host until a hidden cut at 0.65 s, then Messi footage). Counterexample: SOUTHPARK opens on a face and shows South Park at 2.0 s. So 4 of 7 show the subject in frame 1 and 6 of 7 inside 1 s. Source: each A: file, hook section. |
| 1c. Baselines and paid posts open on an abstract product. | **supported** | DISSECTION, 5 of 6: SAT (dark blue frame, generic globe), CHATGPT (prompt box), P-GEMINI (product screen), P-AGENT (event table, no object), P-OPENAI (a dot-lattice code graphic, then stock chalkboard). So 5 of 6 non-hits open on something abstract or generic. Counterexample: NEYMAR opens on a face, like MESSI, and scored 1.8x on TikTok. |

### H2 Share trigger, not engagement bait

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 2a. Hits have no comment call to action. | **supported** | DISSECTION, 7 of 7 hits have no CTA (S5). CHATGPT has a soft CTA at 94% of runtime; P-GEMINI and P-AGENT have CTAs at 91% and 95%. Counterexamples: SAT, NEYMAR and P-OPENAI also have no CTA and are not organic hits, so "no CTA" does not make a hit. |
| 2b. Share rate goes with views. | **supported** | CATALOGUE, TT organic n=580, S2: Spearman +0.37 with era-normalised views, +0.40 with raw views. By era: A +0.41, B +0.33, C +0.49. Like rate is stronger (+0.52). With the likely-boosted posts kept in (n=611) the share-rate value falls to +0.19, partly by the way that class is defined. Counterexamples: 35 of 120 posts at 10x or more have a share rate below the 0.56% median (7424150316377165102, 9.2M, 0.35%; 7223940137816804654, 5.9M, 0.17%; NOLAN twin, 5.0M, 0.23%). Share rate is measured after posting, so this is a link, not a cause. |
| 2c. Comment rate goes with views. | **refuted** | CATALOGUE, TT organic n=580, S2: Spearman -0.30 with era-normalised views, -0.27 with raw views. |
| 2d. Hits give one named kind of person a reason to share. | **untestable here** | The `share_trigger` field is one reviewer's reading after the result was known. No blind coding. SAT was coded "not clear" by a reviewer who knew it was a baseline (A:SAT). |
| 2e. Paid posts have near-zero shares. | **supported** | CATALOGUE, 31 ranked likely-boosted TikToks, share rates 0.0005% to 0.0635%, median 0.007% (S1). Partly true by definition, and "boosted" is inferred, not disclosed (limit 2). |

### H3 Stakes inside 5 s, then a twist

"First turn" = the earliest beat of any type (stakes, open loop, twist or rehook) in the json block of each ANALYSIS.md (S5). The types were not defined before coding and reviewers used them differently. So the lines below say when the first coded beat arrives. They cannot say that an early contrast line or twist is what matters. S5 prints the first beat of each type. In the 7 hits the first stakes beat is at 2.0 to 7.8 s and the first twist is at 3.7 to 65.3 s (SOUTHPARK 59.0 s, BRAIN 65.3 s, TERA-1 17.7 s).

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 3a. Hits have a first coded beat early. | **supported** | DISSECTION, 7 of 7 hits have one between 2.0 and 5.4 s (2.8 to 8.9% of runtime). 5 of 7 turn before 5.0 s (MESSI 2.4, NOLAN 2.0, BRAIN 3.5, IRONMAN 3.7, TERA-1 4.3). SOUTHPARK 5.2 and HOME3D 5.4 are just over. |
| 3b. An early turn separates hits from the rest. | **refuted** | DISSECTION: 5 of 6 non-hits also turn by 5.4 s (CHATGPT 4.2, NEYMAR 4.5, P-OPENAI 4.1, P-AGENT 4.8, P-GEMINI 5.4). SAT's first coded twist is late (18.8 s), but SAT has a proof beat at 4.1 s (A:SAT), so under a wider definition it is early too. An early beat is common to hits and non-hits. |
| 3c. Hits turn again before 40% of runtime. | **supported** | DISSECTION, 6 of 7 hits have two or more turns before 40% (S5). Counterexample: SOUTHPARK has one, then none for 53.8 s. 4 of 6 non-hits also have two or more, so this is also a floor. |

### H4 Edit pace is table stakes

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 4a. Hits, baselines and paid posts share cut rate, shot length and speech rate. | **supported** | DISSECTION, S5. Cuts per 10 s: hits 6.30 to 10.50 (n=7), not-hits 7.18 to 8.90 (n=3), likely boosted 7.25 to 7.84 (P-AGENT, P-OPENAI). Median shot: hits 0.90 to 1.25 s, not-hits 0.92 to 1.13 s. Speech: hits 193 to 224 wpm, not-hits 190 to 207, paid 200 to 207. Music: 5 of 7 hits have it, 2 do not (IRONMAN, TERA-1). |
| 4b. The same edit can land far apart. | **supported** | TERA-1 and TERA-2: one verified same-edit pair, 57.6x gap. CATALOGUE, candidate pairs only: 15 same-length pairs, median gap 3.9x; 14 pairs that also have a caption similarity of 0.85 or more, median gap 3.8x, 5 at 5x or more (S3). One verified pair shows the edit does not fix the result. It does not show the edit never matters. |
| 4c. No edit variable differs at all. | **refuted** | DISSECTION, S5: time to first cut is 0.33 to 1.13 s in hits and 1.13 to 1.63 s in not-hits; 2.25 and 3.34 s in P-AGENT and P-GEMINI. Overlap: BRAIN (hit) and SAT (baseline) both 1.13 s; P-OPENAI 0.63 s. n=13, so treat a fast first cut as a cheap floor, not a proven lever. |

### H5 Paid posts fail on story, not craft

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 5a. Paid posts keep the edit. | **supported** | DISSECTION: P-AGENT 7.25 and P-OPENAI 7.84 cuts per 10 s, inside the hit range (S5). P-GEMINI is slower (first cut 3.34 s, one shot in 3 s) but its count covers the top half only. |
| 5b. Paid posts replace the twist with a feature list and end on a CTA. | **refuted** | DISSECTION, 1 of 3 fits fully (P-GEMINI: walk-through, CTA at 91%). P-AGENT has a twist at 9.5 s and a CTA. P-OPENAI has stakes at 4.1 s, an open loop at 10.9 s, a twist at 38.4 s, payoff at 92%, a hard stop and no CTA, and still has a 0.0020% share rate. The organic baseline CHATGPT has the "paid" pattern: brand at 0.0 s, feature list, first "but" at 70%, payoff at 35%, CTA. |
| 5c. A low share rate shows a paid post failed. | **untestable here** | Bought views dilute every rate. The catalogue has no split of paid and organic views inside one post. |

### H6 Business of a celebrity

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 6a. A celebrity name alone does not lift views. | **supported** | CATALOGUE, TT organic, n=53 captions that name a celebrity: median 1.00x against 1.00x, p = 1.000; share rate 0.28% against 0.60% (S2). Instagram n=40: 0.68x, p = 0.280. Counterexample platform: YouTube Shorts n=42, 1.83x against 0.92x, p = 0.001 (paid not removed). |
| 6b. A money mechanism makes the celebrity story work. | **untestable here** | CATALOGUE, S2: celebrity plus money word n=14, median 5.59x, 6 of 14 hits; no money word n=39, median 0.83x, 9 of 39 hits; permutation p = 0.099. Too few rows to decide. For: MESSI 500x, 7252026667424697642 267x, 7260294417741794603 225x. Against: 7197232368556543278 (Bieber, $200M) 0.4x; 7312297234169777454 (Ohtani, $700M) 0.3x; NEYMAR twin 1.8x; 7290742650192317739 (no money word) 229x. |
| 6c. It needs a news peak. | **untestable here** | No news-volume data. 42 of 53 celebrity captions are in era A (2023), so the pattern has almost no recent test. |

### H7 Picture is b-roll first

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 7a. Hits have a low talking-head share. | **refuted** | DISSECTION: the host is on screen 100% of HOME3D, MESSI and IRONMAN, 95% of BRAIN and 82% of TERA-1 (each A: file, rhythm section). Full-frame face is 17 to 33% in all 7 hits. The format is split screen: b-roll on top, host below. |
| 7b. Joseph's animated style belongs to format 2. | **supported** | DISSECTION: his 17 scene types cover every graphic scene of HOOKS, FORMATS and NOVELTY, and all of PYRAMID except its pyramid. In format 1 they fit about 5 of 52 shots in NOLAN, 9 of 65 in TERA-1, about 20% in IRONMAN, 24% in BRAIN and SAT. |

### H8 Headline number held back; no CTA ending

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 8a. The headline number arrives after 80%. | **refuted** | DISSECTION, 2 of 7 hits: HOME3D ($99,000 at 84%) and BRAIN ($35,000 at 85%, but "2,000,000X" at 62%). MESSI says $1.7 billion at 3.0 s. NEYMAR says $300M at 5 s. The other four hits have no single headline number. |
| 8b. The payoff comes late. | **supported** | DISSECTION, S5: payoff at 84 to 86% in 5 of 7 hits; MESSI 67%, SOUTHPARK 56%. Not-hits also pay off late (NEYMAR 94%, SAT 73%, P-OPENAI 92%), so a late payoff is a floor. CHATGPT pays off at 35% and is a baseline. |
| 8c. The ending is an opinion or a hard stop, not a CTA. | **supported** | DISSECTION, 7 of 7 hits: opinion in 5, question in MESSI, hard stop in NOLAN (S5). |

### H9 A new picture at least every 1.5 s

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 9a. Format 1. | **refuted** as written ("at least every 1.5 s"). The weaker claim "the median shot is under 1.5 s" is **supported**. | DISSECTION, 7 of 7 hits have a median shot of 0.90 to 1.25 s (S5). Not-hits have the same (0.92 to 1.13 s). But a median is not "every": BRAIN has 23 of 70 shots longer than 1.5 s (longest 3.71 s), the baseline SAT has 19 of 59, and SOUTHPARK slows to 4.9 and 5.3 cuts per 10 s in its last two thirds (about one cut per 2 s). |
| 9b. Format 2, by scene or shot. | **refuted** | DISSECTION, 4 of 4: median shot 3.43 to 4.14 s in the hits and 3.67 s in PYRAMID (S5). |
| 9c. Format 2, by new on-screen element. | **refuted** | DISSECTION, by median element gap it is met in 2 of 4: HOOKS 1.2 s and FORMATS 0.6 s; not met in PYRAMID 2.25 s and NOVELTY 3.25 s. The FORMATS median is unstable (0.6 to 2.0 s across detector thresholds) because onsets come in bursts and then hold; its mean gap is about 2.6 s (3.8 onsets per 10 s) (A:FORMATS). No reel has a new element in every 1.5 s. Two detectors were used, so do not pool. Caption words (about 0.3 s each) and continuous motion do beat 1.5 s in all four. |

### H10 Repost outcomes are distribution luck

| Sub-claim | Verdict | Evidence |
|---|---|---|
| 10a. An identical file can differ by 50x. | **supported** | TERA-1 2.3M against TERA-2 39.9k, 57.6x (S3; PAIR-COMPARISON.md). |
| 10b. Large gaps are normal. | **supported** | CATALOGUE, 23 candidate TikTok repost pairs (caption match; files not compared except Terafab): median 3.8x, range 1.0x to 57.6x, 8 pairs at 5x or more (7424150316377165102 9.2M then 613.5k; 7434544364308729134 4.2M then 270.4k). Strict subset (length within 1 s and caption similarity 0.85 or more): 14 pairs, median 3.8x, 5 at 5x or more. Format 2, 8 candidate pairs: median 3.1x, range 1.1x to 6.2x (S3). The counts were taken at different post ages. |
| 10c. A repost is penalised (the gap is not only luck). | **untestable here** | CATALOGUE, S3: the first post has more views in 17 of 23 candidate pairs. No significance test fits: three videos sit in more than one pair, the creator chose which posts to repeat, and the first post had longer to collect views. He reposts winners, and a winner's second run should fall back by chance alone. The split shows it: where the first post was 2x its era median or more, the first wins 15 of 17; where it was under 2x, the first wins 2 of 6 and the repost gets a median 1.37 times the views. Selection and a penalty cannot be told apart. Format 2: HOOKS is itself a repost that beat its original 2.3x (DZZ-Lj6uwM5 569k, then De_5mQ0R8PE 1.3M), on an account whose median was rising. |
| 10e. A hit's topic stays strong on a repost. | **supported** as a median, with a wide range | CATALOGUE, S3, candidate pairs. First post a hit (10x or more): 12 pairs, repost median 10.8x the era median, range 1.1x to 35.1x; strict subset 8 pairs, median 10.8x, range 1.1x to 32.2x. First post at 2x or more: 17 pairs, median 7.9x, range 0.1x to 35.1x; strict subset 12 pairs, median 4.1x. First post under 2x: 6 pairs, median 0.6x. Counterexample: TERA-2 at 1.2x, the one verified same edit. The creator picked which posts to repeat, so this is not a forecast for any one repost. |
| 10d. Share rate explains which post of a pair wins. | **refuted** | CATALOGUE, S3, 23 candidate pairs: the post with more views has the higher share rate in 12 of 23. The median share-rate ratio inside a pair is 1.19x, while the median view ratio is 3.8x. So inside a pair the share rate moves much less than the views do. |

## 3. Format 1 playbook: split-screen story

### 3.1 Topic selection

Topic has the only catalogue-level signal. Every line here is CATALOGUE and EXPLORATORY (limit 9). Use the lines to rank ideas. Do not use them to block an idea: 22 posts at 50x or more have no object word, and 3 of the 7 dissected hits miss the list (1a). Code the caption and the spoken hook apart, because they differ (HOME3D has a question caption and a statement hook).

1. **Rank a story with a physical thing a camera can show first.** A device, a building, a material, a lab result, a vehicle. TT organic n=580, S2: physical tech and science bucket n=126, median 5.49x against 0.73x, 38% hits against 16%, p < 0.001. Era medians: A 1.84x, B 8.43x, C 1.35x. The lift in era C is much smaller than in era B.
2. **Science results that open with "Scientist(s)..." are the best small group.** n=12: median 12.23x, 67% hits, share rate 1.34%, p = 0.003 (S2). 9 of the 12 open with the literal words "Scientists just": 13.12x, p = 0.010. Era B n=5 median 13.12x; era C n=6 median 20.15x. Twelve posts is a small group and neither p value clears the corrected level. Example: 7550297830263475487 (1.6M, share rate 2.20%).
3. **"This company / this guy / this engineer + did a concrete thing" is a lead.** n=38: median 2.63x against 0.88x, p = 0.019 (S2). Instagram n=29: 4.13x, p = 0.003. 15 of the 38 have no object word. The template alone does nothing: "This/These" with no object word, n=112, median 0.79x.
4. **Creator tools and how-to have scored low on the story account since 2024; personal posts scored low in every era.** Section 1, row 2. In era A creator tools scored 4.48x, so that result moves with time. Personal or mindset posts: era A 0.08x (n=14), era B 0.12x (n=7), none in era C. Rank both low and keep them eligible as test variants.
5. **A celebrity or a tech brand is not a signal by itself.** Celebrity: 6a above. Tech brand named in the caption: n=89, 1.08x, p = 0.743; era C median 0.80x, 11% hits (S2).
6. **Words that test as neutral on TikTok**: "just" (p = 0.442), any digit (p = 0.229), a money figure (p = 0.772), "future of" (p = 0.968), "insane/crazy/wild" (p = 0.637), "forever" (n=14, 2.60x, p = 0.218). On Instagram "just" (2.34x, p = 0.004) and "forever" (n=13, 11.09x, p = 0.002) test well and digits test badly (0.45x, p = 0.006). The platforms disagree, so treat these words as free choices.
7. **Question captions and first-person captions: no evidence either way.** Question: n=53, median 0.69x, p = 0.286, but 21% reach 10x, the same as the rest. 34 are in era A, 19 in era B (6 of them hits) and none in era C. First person: n=24, 0.50x, 8% hits, p = 0.181. Both stay eligible for tests.

Kallaway says topic is 80% of the result (CREATOR, KM). The catalogue agrees on direction. It cannot give a percentage.

### 3.2 Hook spine: first 3 s and first 7 s

Ranges come from the 7 organic hits (DISSECTION, S5). They describe what the hits did. Baselines usually meet them too, and some hits miss them (see the last column). Use each row as a review prompt, not a pass or fail gate.

| Time | Default | Range in hits | Counterexample |
|---|---|---|---|
| 0.0 s | Put the subject in frame 1, top half, host below. | 4 of 7 show the subject in frame 1; 6 of 7 inside 1 s | MESSI (0.65 s) and SOUTHPARK (2.0 s) open on the face; NOLAN shows the subject at 0.3 s |
| 0.0 to 0.5 s | Add a label over the b-roll: 3 to 5 words, boxed. | HOME3D "FUTURE OF HOMEBUILDING" 0.5 s; BRAIN "MAJOR COMPUTING BREAKTHROUGH" 0 to 2.8 s; TERA-1 title card 0.5 to 4.1 s; IRONMAN lower third and red arrow 0.4 s | SAT also has a label ("THE FUTURE / AI SATELLITES"), so a label does not rescue a weak picture |
| by 1.13 s | Make the first cut. | 0.33 to 1.13 s (median 0.50) | not-hits 1.13 to 1.63 s; P-OPENAI 0.63 s |
| 0 to 3 s | Show 3 to 5 shots. | 3 to 5 (median 4) | SAT has 5 and is a baseline |
| 0 to 3 s | Say one plain statement that names the subject and what it did. | "This company 3D printed an entire neighborhood" (HOME3D); "This guy's building a real Iron Man suit in his garage" (IRONMAN). All 7 spoken hooks are statements; a question hook is untested here | BRAIN's line is vague until 6.8 s and still hit |
| by 2 to 3 s | Make the topic clear. | 2.0 to 6.8 s (median 2.5) | SOUTHPARK 4.5 s and BRAIN 6.8 s are slower and hit; not-hits 1.5 to 3.0 s: clarity alone is not enough |
| 2.0 to 5.4 s | Land the first beat that raises interest: a stake, a number, a contrast ("but get this") or a problem. | first coded beat of any type 2.0 to 5.4 s (median 3.7); 2.8 to 8.9% of runtime. By type: first stakes beat 2.0 to 7.8 s; first twist 3.7 to 65.3 s | 5 of 6 non-hits are as early; SAT's first twist is at 18.8 s but it has a proof beat at 4.1 s, and it holds its best image (a car in a driveway) to 4.0 s |
| by 7 s | The viewer knows the subject, the stake and one open question. | all 7 hits | P-OPENAI also does this |

Kallaway's own hook rules (CREATOR, KM): topic clarity plus curiosity; a three-step hook (context, interjection with a contrast word, snapback); four aligned hooks (visual, spoken, written, audio); 3 to 5 big words on screen. The dissection matches the aligned-hooks and big-words claims in the label rows above. It cannot test the three-step order.

### 3.3 Script beats and timing

All percentages are of runtime. DISSECTION, 7 hits, S5.

| Beat | Target | Range seen |
|---|---|---|
| Hook statement | 0 to 4% | topic clear at 2.0 to 6.8 s |
| First beat (any type) | 3 to 9% | 2.8 to 8.9% |
| Context and proof (who, where, how it works) | to about 40% | 6 of 7 hits place two or more turns before 40%; SOUTHPARK places one |
| Turns ("rehooks") | 3 to 7 in total, one every 10 to 28 s | median 5 turns, median 15.5 s per turn |
| Longest stretch with no turn | no target | 23 to 68% of runtime (median 41%); SOUTHPARK 53.8 s and TERA-1 52.4 s. The range is too wide to set a limit, and reviewer coding varies |
| Payoff (the cost, the result, the "so what") | 56 to 86%; aim for 84 to 86% | 5 of 7 at 84 to 86% |
| Ending | last line, then stop | opinion x5, question x1, hard stop x1; no CTA in 7 of 7 |

- **Length**: 46.5 to 93.6 s in the dissected hits. CATALOGUE: posts at 10x or more run 48 to 93 s, median 66 s, n=120 (S2). Use 45 to 95 s as the production default. Shorter cuts are allowed as test variants: 30 to 45 s has a median of 0.49x and 6 of 45 hits (13%); under 30 s has 0 of 10, which still allows a hit rate of up to 26%. Above 45 s length shows no trend (Spearman +0.03, n=525).
- **Speech rate**: 193 to 224 wpm, median 206 (S5). That is about 3.4 words per second, so a 66 s script is about 225 words.
- **Numbers**: 3 to 8 in the script (S5). Place them where they serve the story. Front-loading works (MESSI, $1.7 billion at 3 s) and holding back works (HOME3D, $99,000 at 84%). See 8a.
- **Brand or company name**: late is fine. ICON is first named at 12.9 s in HOME3D; Cortical Labs at 79.7 s in BRAIN. The baseline CHATGPT names the brand at 0.0 s and nine times in all.
- **Turn wording**: Kallaway says "hook, dance, hook again" with "but" and "therefore" (CREATOR, KM). Seen: "but get this" (HOME3D 5.4 s), "one massive problem" (BRAIN 65.3 s, 70%).
- **Ending wording**: Kallaway says the last line reopens a loop (CREATOR, KM). Seen in 5 of 7 as an opinion about the future ("Never bet against Elon", TERA-1). Not seen in NOLAN (fact card, hard stop).

### 3.4 Edit and visual spec

DISSECTION, S5 and the A: files. H4 says these do not make a hit. They are what the format looks like, and a starting template.

| Variable | Target range | Notes |
|---|---|---|
| Layout | split screen 51 to 80% of runtime, full-frame host 17 to 33%, the rest picture-in-picture or full b-roll | HOME3D 77.1 / 17.3 / 5.6; TERA-1 51 / 21 / 10 plus 18 full b-roll; IRONMAN 80 / 20 |
| Host | on screen 82 to 100% | 7a |
| Cuts per 10 s | 6.3 to 10.5 (median 7.6) | first third is fastest: HOME3D 10.9 / 7.9 / 9.4; NOLAN 11.5 / 8.5 / 6.0; BRAIN 9.6 / 6.4 / 6.4 |
| Median shot | 0.90 to 1.25 s | |
| B-roll source | real footage of the subject: news, press, renders, screen recordings | the baseline SAT opens on a generic globe |
| On-screen labels | boxed label in the hook; arrows that point at the object | BRAIN and IRONMAN use a red arrow |

Kallaway says he alternates full screen and split screen and uses 10 to 12 stock edit moves (CREATOR, KM). The layout shares above match the first claim. The second was not counted.

### 3.5 Captions

DISSECTION. Two styles appear in hits, so style is a free choice inside a brand.

- 2 to 3 words per caption chunk, on the seam between b-roll and host (HOME3D: gold serif).
- Word-by-word pop-in (SOUTHPARK: yellow; BRAIN: yellow with a brown outline).
- OCR text-event counts (13.4 to 29 per 10 s) are inflated. Do not use them as a target.

### 3.6 Sound

DISSECTION, S5.

- **Voice**: the host's own voice, 193 to 224 wpm. Kallaway says he records each line 4 to 5 times (CREATOR, KM).
- **Music**: optional. 5 of 7 hits have it at 80 to 167 BPM. IRONMAN and TERA-1 have none. In HOME3D it starts at about 13 s, after the hook.
- **Sound effects**: 0.3 to 1.4 per 10 s by tool count. Unverified. Use them on label pops and turns, and do not tune to a number.

### 3.7 Format 1 beat spine

```mermaid
flowchart TD
  A["Frame 1: subject on top, host below, boxed label"] --> B["First cut by 1.13 s; 3 to 5 shots in 3 s"]
  B --> C["Hook statement: names the subject and what it did"]
  C --> D["First beat (stake, number or contrast) at 2.0 to 5.4 s"]
  D --> E["Context and proof to about 40%"]
  E --> F["Turns: 3 to 7 in total, one every 10 to 28 s"]
  F --> G["Payoff at 56 to 86% of runtime"]
  G --> H["Ending: opinion or hard stop, no CTA"]
```

## 4. Format 2 playbook: education reel with motion graphics

Evidence here is thin (limit 4). Three hits and one baseline share almost every measurable trait. Read each rule as "what the format is", not "what makes it win", unless the line says CATALOGUE.

### 4.1 Topic and first line

Every line here is CATALOGUE and EXPLORATORY: the patterns were written after reading the top posts. S4 runs 24 tests; the corrected level is 0.0021.

1. **A superlative promise about an outcome the viewer wants is the best-supported first line. Treat it as a test variant, not a rule.** IGM n=151, S4: n=16, median 3.14x against 0.89x, 6 of the 13 posts at 5x or more, p < 0.001. HOOKS ("a hook so good it is scientifically impossible to skip") and NOVELTY ("get people addicted to your storytelling") match. FORMATS, the 880k hit, does not: it opens "There's a new type of content that is starting to crush" and matches only the news words. Controls: with the 8 later reposts dropped and views divided by the month median of the posts that remain (n=143), the pattern keeps n=12, median 3.83x against 1.00x, 6 posts at 5x or more, p = 0.0008; shuffled inside each month p = 0.0014. Sensitivity: with month medians built from all rows, before the repost drop, the same 12 posts give 3.46x against 0.97x, p = 0.0014, and inside each month p = 0.0050. So the blocked result clears the corrected level on one denominator and not on the other. Caution: the 12 posts have 11 distinct opening lines (DY4l4A5u4UG and DcG7p_XOf4R share one; DZZ-Lj6uwM5 and Dac3WJ-Ov3b differ by one word), and 4 of the 12 sit under 1x (DbdRo3nuQyn 0.8x, DafeclSuRRe 0.8x).
2. **Patterns with no proven lift** (all S4; "controls" as in point 1): "here's how / this is how" n=44, 1.27x, p = 0.168 (controls n=41, 1.07x, p = 0.479); a digit or list n=44, 0.78x, p = 0.108 (controls 0.93x, p = 0.440); naming Claude, ChatGPT or AI n=27, 1.28x, p = 0.135 (controls n=26, 1.34x, p = 0.030); news words ("just", "you can now", "new") n=13, 1.54x, p = 0.086 (controls 2.00x, p = 0.022; without the one reel tagged as a paid partnership n=12, 2.02x, p = 0.024). The last two do not clear the corrected level. They are leads for a test (section 8).
3. **Patterns that lean weak before controls and are flat after**: "the reason your..." pain diagnosis n=11, 0.57x, p = 0.116 (controls 1.00x, p = 1.000); "if you want..." n=10, 0.65x, 0 posts at 5x (controls 0.96x, p = 0.841). The baseline PYRAMID opens "This visual explains why you're having trouble growing". It reads like a pain diagnosis, but it matches none of the tested patterns, so it is not an example of one.
4. **Length**: free. Spearman with views -0.11 (S4). Posts at 5x or more appear in every length band; 10 of 13 run 75 s or more.

### 4.2 Hook spine: first 3 s and first 7 s

DISSECTION: HOOKS, FORMATS, NOVELTY; PYRAMID for contrast.

| Time | Do this | Seen in hits | Baseline PYRAMID |
|---|---|---|---|
| 0.0 s | Title card on top (question or promise), graphic in the centre, speaker card below. | all three | same |
| 0 to 3 s | Show proof or the thing itself, readable. | FORMATS: grid of reels with green view pills, 1.1M to 4.1M, in frame 1 | a blurred pyramid and a small follower counter: a teaser, not a reveal |
| 1.0 to 3.8 s | Make the topic clear. | 1.0 to 3.8 s | 3.0 s |
| 3.0 to 5.5 s | Name the method. | FORMATS "application content" 3.0 s; HOOKS "Triple Hook Method" 4.0 s; NOVELTY "illusion of novelty" 5.5 s | "format pyramid" 4.5 s: same move |
| by 7 s | Show the map: the list of steps or chapters. | HOOKS three chapter rows; NOVELTY four-step map at 7 s | pyramid overview at 5.4 s: same move |
| first hard cut | No need to hurry. | 3.04 to 4.75 s (FORMATS 3.04, HOOKS 4.04, NOVELTY 4.75). HOOKS has an in-shot scene swap at 1.50 s, which is not a cut | 3.67 s |

The hook mechanics are the same in the baseline. What differs is the proof on screen (FORMATS) and, in two of the three hits, a superlative promise in the first line (4.1). One baseline cannot show that either one matters.

### 4.3 Script beats and timing

Percentages are of runtime. DISSECTION, S5.

| Beat | Target | Hits | Baseline PYRAMID |
|---|---|---|---|
| Promise and title | 0 to 3% | topic clear 1.0 to 3.8 s | 3.0 s |
| Method named, map shown | 3 to 8% | 3.0 to 7 s | 4.5 to 5.4 s |
| Steps, each applied to one running example | 8 to 65% | NOVELTY runs one example (water) through every step; HOOKS writes a hook on a script card; FORMATS shows example reels | 12 format names as thumbnails, none applied |
| Turns | about 3, one every 30 to 45 s | 3 in each hit; first at 5.8 s (HOOKS), 28.4 s (FORMATS), 30.0 s (NOVELTY) | 1 turn, at 54.0 s (71%) |
| Payoff | 66 to 83% | 66, 80, 83% | 82% |
| First CTA ask (the end card or the spoken keyword, whichever comes first) | 91 to 93% | 91.8% (NOVELTY, spoken), 92.1% (FORMATS, spoken), 92.8% (HOOKS, card) | 91.4% (spoken) |
| Closing line after the CTA | last 1 to 3 s | HOOKS speaks the keyword at 132.0 of 134.2 s (98.4%) | "So you know exactly what to make" |

- **CTA events, stored apart** (S5): HOOKS has a lead-in line at 121.4 s (90.5%), the end card at 124.5 s (92.8%) and the spoken keyword at 132.0 s (98.4%). FORMATS speaks the keyword at 84.0 s (92.1%) and shows the card at 84.6 s (92.8%). NOVELTY and PYRAMID speak the keyword at 91.8% and 91.4%; their card start was not coded.
- **Length of the dissected reels**: 91.2 to 134.2 s (hits), 76.5 s (baseline).
- **Speech rate**: 207 to 228 wpm (hits), 202 (baseline).
- **The two script differences between hits and baseline** are the worked example and the number of turns. This rests on one baseline, so it is a hypothesis to test (section 8, experiment 5), not a rule.

### 4.4 Layout zones

DISSECTION, confirmed by eye on 30-frame contact sheets of all four reels.

| Zone | Content |
|---|---|
| Top third | title or chapter text: bold sans with one italic serif word, red underline or box |
| Centre | the animation or object |
| Bottom third | masked speaker card, present in every graphic scene |
| Alternate | full-screen face between graphic scenes: 26.8 to 29.9% of runtime |
| End | light card with "Comment 'KEYWORD'" and a preview of the offer |

### 4.5 Motion-graphics spec

DISSECTION, S5 and the A: files.

| Variable | Range |
|---|---|
| Hard cuts per 10 s | 1.75 to 2.09 (hits), 2.35 (baseline). With in-shot scene swaps counted: 1.86 to 2.46 (hits), 2.62 (baseline) |
| Median segment | 3.43 to 4.14 s; longest 10.16 to 15.67 s |
| New scene | about every 4 to 5 s |
| New element on screen | 3.2 to 5.7 per 10 s (two detectors; do not pool) |
| Motion | present in 88% of 1 s windows (HOOKS) |
| Caption words | 3.45 to 3.7 words per second, 1 to 3 word chunks |
| Text events | 6.8 to 8.3 per 10 s (hits); 10.5 (baseline has more text, not less) |
| Music | 91 to 120 BPM in two hits; none in FORMATS |
| Sound effects | 1.9 to 2.7 per 10 s by tool count, unverified |
| Scene types per reel | 7 to 10 of Joseph's 17 in the hits; 6 in the baseline |

### 4.6 Joseph's claims, checked

| Claim (JN) | Verdict | Evidence |
|---|---|---|
| "28% A-roll and text, 72% full-screen animation" | The number is **supported**. The wording is **refuted**. | DISSECTION: full-screen face is 27.7% (HOOKS), 29.9% (FORMATS), 26.8% (NOVELTY), 28.6% (PYRAMID). But the speaker card stays on screen in every graphic scene, so the 72% is split screen, not full-screen animation. The split is the same in the baseline, so it does not explain a hit. |
| "A new element or scene every 0.5 or 1 second" | **refuted** for scenes | Scenes change about every 4 to 5 s; median segment 3.43 to 4.14 s. Element gaps: median 0.6 s (FORMATS, in bursts, mean gap about 2.6 s), 1.2 s (HOOKS), 2.25 s (PYRAMID), 3.25 s (NOVELTY). Caption words meet the claim in all four; elements meet it by median in FORMATS only. The baseline has more hard cuts per 10 s than all three hits (2.35 against 1.75 to 2.09). |
| Fundamental 1: layout in thirds | **supported** in 4 of 4 | section 4.4 |
| Fundamental 2: cinematic text | **supported** in 4 of 4 | bold sans plus italic serif word, red underline or box, seen in all four |
| Fundamental 3: palette (dark or off-white ground, one red accent) | Strict rule **refuted** in 4 of 4. Loose rule **supported** in 4 of 4. | See 4.7. |
| Fundamental 4: backgrounds (dark dotted with vignette; light half-tone with grid) | Light ground **supported** where it appears. Dark ground **refuted** as a requirement. | See 4.7. |
| Fundamental 5: shape theory (circles, rounded squares, pills, thin strokes) | **supported** by eye in 4 of 4. The 20 px radius is **untestable here** (no source files). | A: files, fundamentals section |
| 17 scene types | **supported** as a vocabulary for format 2 | They cover every graphic scene in the hits. The PYRAMID diagram fits none. Format 1 fit is 24% or less (7b). |
| Workflow (Figma boards, Remotion, speaker mask, sound cue sheet) | **untestable here** | Joseph shows no method for his numbers and no source files. |

### 4.7 Palette and background, rescored under one rule

The ANALYSIS.md files scored these two fundamentals under different rules. They are not comparable as written. All four reels were rescored here under one rule.

**Rule.** Sample one frame per second at 720 px wide. Use the top 60% of the frame. Cut it into 40 px blocks. A block is "ground" when its luma range is under 28 and its mean luma is under 16 (dark) or over 150 (light). A frame is a "graphic frame" when at least 35% of its blocks are ground of one kind. The ground is "textured" when the median block standard deviation is 1.0 or more. Colour pixels are counted as a share of all pixels in the cropped zone, not of the ground only. Count the share of graphic frames with more than 0.3% saturated red, green or other pixels. Then check by eye on a 30-frame contact sheet, because small green marks fall under the pixel threshold. Script: S6.

| Reel | Dark ground (S6) | Light ground (S6) | Red in graphic frames (S6) | Green, by eye |
|---|---|---|---|---|
| HOOKS (top hit) | flat black: 73 frames, 0% textured | 18 frames, 100% textured | 32% of frames | graph, bars, check marks, a line: 3 or more scenes |
| FORMATS (hit) | 56 frames, 100% textured | none caught at 1 fps | 14% | view pills on the opener, timeline nodes: 2 scenes |
| NOVELTY (hit) | 66 frames, 48% textured (mixed) | 15 frames, 100% textured | 53% | highlighted text, a gauge: 2 to 3 scenes; also blue icons and a pink clock |
| PYRAMID (baseline) | 51 frames, 88% textured | 5 frames, 100% textured | 98% | pyramid levels in one scene |

**Result.**
- "One accent colour only" fails in all four. "Red is the main accent and green marks a positive value" passes in all four.
- The baseline uses the most red (mean 8.71% of pixels against 0.34 to 1.10% in the hits).
- The top hit has a flat black ground with no dots. The baseline follows the dotted-ground rule.
- So neither fundamental separates the hits from the baseline. Follow them for a consistent look. Do not expect views from them.

### 4.8 CTA and keyword funnel

| Fact | Evidence |
|---|---|
| 152 of 155 reels carry a comment keyword. The 151 reels with view counts use 74 distinct keywords. | CATALOGUE, IGM, S4 |
| Median comment rate 1.76%; the 3 reels with no keyword have 0.04%. | CATALOGUE, S4 |
| Comment rate does not go with views (Spearman +0.03). Nor does like rate (+0.06). | CATALOGUE, n=151, S4 |
| The comment rate differs a lot between reels. Highest: DXeYa7IDi38 8.5%; DauxXTtu2v_ 8.4% (a database, 29,000 comments, 31 s). Lowest keyword medians: BLUEPRINT 0.28%, LAUNCH 0.87%. The offer is the likely cause, but reels also differ in topic, length and age, so S4 cannot isolate the offer. | CATALOGUE, S4 |
| A public comment is not a conversion. S4 sees comments only. It cannot see whether the DM was sent, opened or led to an email or a sale. | limit of the data |
| The same keyword gives very different views: HOOKS n=14, 14.8k to 1.3M; FORMATS n=8, 26.1k to 880k. | CATALOGUE, S4 |
| The first CTA ask comes at 91.4 to 92.8% of runtime. The card shows the keyword and a preview of the offer, and the host says the keyword. | DISSECTION, 4 of 4, S5 |
| The keyword on the card and the keyword in the voice differ in two hits. HOOKS: the card says "hook", the voice says "hooks". FORMATS: the card says "Format", the voice says "formats". The catalogue lists singular and plural as separate keywords (HOOK n=4, HOOKS n=14; FORMAT n=1, FORMATS n=8). The data do not show whether his DM automation accepts both forms. | DISSECTION, A:HOOKS, A:FORMATS; CATALOGUE, S4 |
| The offers differ in kind: HOOKS offers a training video, NOVELTY a Claude skill plus a breakdown, PYRAMID a database. The reviewer judged the NOVELTY offer more attractive than the PYRAMID one. No data here compares offer types on conversion. | DISSECTION, opinion |
| Kallaway says this account has "no viral videos" and is "designed only for conversion", with every CTA routed to a lead magnet by DM automation; he ranks emails first, followers second, views third. | CREATOR, KM |

What is missing: DMs sent, emails captured and sales. Without them the funnel after the comment is unmeasured. Views are the wrong success measure for this format by the creator's own account.

### 4.9 Format 2 flow

```mermaid
flowchart TD
  A["Title card plus promise line (test variant)"] --> B["Proof or the thing itself, readable, in 3 s"]
  B --> C["Name the method at 3.0 to 5.5 s"]
  C --> D["Show the map by 7 s"]
  D --> E["Steps; a running example is a test variant"]
  E --> F["About 3 turns, one every 30 to 45 s"]
  F --> G["Payoff at 66 to 83% of runtime"]
  G --> H["First CTA ask at 91 to 93%: comment KEYWORD; every keyword form fires the DM"]
  H --> I["One closing line, then stop"]
```

## 5. Script templates

### 5.1 Format 1 template

Target: 50 to 80 s, 170 to 270 words at about 206 wpm. Fill every bracket. Percentages are of runtime. Word counts in this section are the whitespace-separated words of the spoken lines. This template is the default variant. It follows what the 7 hits did. It is not a proven recipe.

| % | Beat | Line to write | Picture |
|---|---|---|---|
| 0 to 4 | Hook | "This [company / person / group of scientists] [just] [did one concrete thing to a physical object]." | Frame 1: [the object] on top, host below. Label: [3 to 5 words]. First cut by 1.1 s. |
| 3 to 9 | First turn | "But [the surprising part / the number / the catch]." | [the object doing the surprising thing], arrow on it |
| 9 to 25 | Context | "[Who they are]. [What problem they went after]. [How the thing works, in two plain sentences]." | real footage of [maker, place, mechanism]; new shot each sentence |
| 25 to 40 | Turn 2 | "And here's where it gets [better / strange]: [second fact that raises the stake]." | [proof shot: number on screen] |
| 40 to 60 | Proof | "[Evidence it works: a test, a customer, a measurement]." "[Named source]." | [test footage, chart, press clip] |
| 60 to 75 | Turn 3 | "There is one [problem / question]: [the real obstacle]." | host full frame for the line |
| 75 to 86 | Payoff | "[The cost, the date or the result that answers the hook]." | [the number, large, on the object] |
| 95 to 100 | Ending | "[One opinion about what this means]." Stop. No CTA. | host or the object; hard cut |

Hard check before recording: every claim has a source you can name. Review prompts (not gates): the hook is one plain statement (a question hook is an untested variant); no brand in the first line unless the brand is the story; 3 to 7 turns.

**Worked example (neutral topic; the facts are invented to show the form, and a real script needs sourced facts).** About 54 s, 184 words.

| Time | Line | Picture |
|---|---|---|
| 0.0 | "This company just built a road that charges your car while you drive." | Car on a dark road with a glowing strip, host below. Label: "THE ROAD IS THE CHARGER". Cut at 0.5 s. |
| 3.8 | "But the crazy part is what's under it." | Crew lifting a road panel, arrow on the coil |
| 6.1 | "They bury copper coils a few inches under the asphalt. When a car with a receiver drives over, the coils send power up through the air, the same way a phone charges on a pad." | Coil close-up, cutaway render, phone on a pad |
| 16.3 | "And here's where it gets better: the car never has to stop. A test bus ran a full day on a battery a third of the normal size." | Bus on the test track, battery graphic shrinking |
| 24.5 | "That matters because the battery is the most expensive part of an electric car. A smaller one makes the whole car cheaper." | Battery pack on a factory line, price tag graphic |
| 30.9 | "There is one massive problem. Every mile of this road costs millions to build." | Host full frame, then road crew |
| 35.0 | "So they are not paving highways. They are starting with bus lanes and taxi lines, where the same vehicles pass all day." | City bus lane, taxi line at an airport |
| 41.4 | "The first public mile opens next year, and a full charge on it costs about the same as plugging in at home." | Map with one highlighted mile, the price large on screen |
| 47.8 | "I think in ten years, stopping to charge is going to sound as old as stopping for a pay phone." | Host, hard cut |

Turns at 3.8 s (7%), 16.3 s (30%), 30.9 s (58%). Payoff at 41.4 s (77%). No CTA. Times are word count at 206 wpm.

### 5.2 Format 2 template

Target: 65 to 135 s, 230 to 480 words at about 215 wpm. Length is a free choice in this format (4.1). Fill every bracket.

| % | Beat | Line to write | Screen |
|---|---|---|---|
| 0 to 3 | Promise | Variant A (superlative): "Here's how to [get outcome] so [superlative: good / fast / easy] that [strong result]." Variant B (news, as FORMATS): "There's a new [thing] that [result]." | Title: "[How To ...]" with one italic word. Centre: [proof or the finished thing, readable]. Speaker card below. |
| 3 to 5 | Method | "It's called [the method name]." | method name in a boxed label |
| 5 to 8 | Map | "It has [N] steps." | list of [N] chapter rows |
| 8 to 30 | Step 1 | "Step one: [rule]. For example, [apply it to the running example]." (Variant: show a different real example per step, as FORMATS does.) | the example on a card, changed live |
| 30 to 50 | Step 2 plus turn | "Step two: [rule]. But most people [common mistake]. [Apply to the example]." | before and after of the example |
| 50 to 66 | Step 3 | "Step three: [rule]. [Apply to the example]." | the example, now complete |
| 66 to 83 | Payoff | "Put together, [the finished example]. That is why [the promise holds]." | full finished example; chapter list ticks off |
| 91 to 93 | CTA | "Comment [KEYWORD] and I'll send you [one concrete thing they can use today]." | light end card: "Comment '[KEYWORD]'" and a preview of the thing |
| 97 to 100 | Close | "[One line on what they can now do]." | full-screen face, stop |

Hard checks before recording: every claim has a source; a test comment with each keyword form on the card or in the voice fires the DM (default: use one form in both places). Review prompts (not gates): which promise variant this reel uses; whether it uses one running example or a new example per step; about 3 turns; the offer is named concretely (the hits offer a training video, a Claude skill and example reels); the keyword is one word.

**Worked example (neutral topic; variant A, with a running example).** About 65 s, 234 words.

| Time | Line | Screen |
|---|---|---|
| 0.0 | "Here's how to remember a name so well it is almost impossible to forget." | Title: "How To Never Forget A *Name*". Centre: a name badge that fades, then snaps back sharp. |
| 3.9 | "It's called the three-anchor method." | boxed label "Three-Anchor Method" |
| 5.3 | "It has three steps, it takes about ten seconds, and you can use it on the very next person you meet." | three chapter rows: Say, Picture, Link |
| 11.2 | "Step one: say it back at once. You meet a woman called Dana. You don't just nod. You say, 'Good to meet you, Dana.' Saying it out loud forces you to hear it." | speech bubble with "Dana" lighting up; chapter row 1 highlighted |
| 20.4 | "Step two: picture it. But this is where most people go wrong. They try to picture the letters, and letters do not stick. Your memory keeps things, not spellings. So turn the name into a thing. Dana sounds like 'day', so see a huge sunrise right behind her head." | the wrong way crossed out in red; a sunrise icon behind a user illustration |
| 34.0 | "Step three: link it to where you are. You met Dana at the bike shop. So now the sunrise is coming up over a row of bikes. It looks a little silly, and that is the point, because odd pictures are the ones you keep." | line roadmap: Dana, sunrise, bike |
| 46.6 | "Now watch what happens a week later. You walk past the bike shop. Bikes, sunrise, day, Dana. You did not memorise the name. You built three roads back to it." | the three anchors light up in turn; chapter rows tick green |
| 55.0 | "And that is why one anchor fails and three hold. You only need one of them to survive." | graph: one line falls, three stay up |
| 60.0 | "Comment NAMES and I'll send you a drill with twenty faces." | light end card: "Comment 'NAMES'", preview of the drill page |
| 63.1 | "Try it on the next person you meet." | full-screen face, stop |

Turns at 20.4 s (31%), 46.6 s (71%), 55.0 s (84%). Payoff at 46.6 s (71%). First CTA ask at 60.0 s (91.9%), inside the 91.4 to 92.8% seen in the four reels. Times are word count at 215 wpm.

## 6. What NOT to copy

1. **Likely-boosted view counts.** 31 ranked TikToks hold 205.8M views with a median engagement rate of 0.11% (S1). P-OPENAI has 43.1M views and 878 shares. "Boosted" is inferred from the rates (limit 2). Do not use such a post as a model of what works.
2. **A celebrity name, a tech brand name or a money figure as the lever.** 6a; section 3.1 points 5 and 6.
3. **2023 patterns.** Creator tools (4.48x in era A, 0.45x in era C), tech brands (era A 3.20x, era C 0.80x) and most celebrity hits belong to era A (S2).
4. **A caption form as if it were the hook.** Captions and spoken hooks differ (HOME3D). Question and first-person captions have no evidence either way (section 3.1 point 7).
5. **A comment CTA on a format 1 story, as a default.** 0 of 7 hits have one, and comment rate runs against views (2a, 2c). This is an observation on 7 videos. A CTA variant is a fair test.
6. **Format 2 comment rates as a benchmark for anything else.** They come from the keyword offer (limit 5).
7. **Joseph's "new scene every 0.5 to 1 s".** Refuted (4.6). Building to it wastes animation work.
8. **"One accent colour only" and "dotted dark ground" as rules that earn views.** 4.7.
9. **Comparing cut rates across the two formats.** Limit 3.
10. **Claims the video never proves.** NOLAN says the director wanted a real bomb and never supports it (A:NOLAN). It hit anyway. Copying that risks trust and takedowns.
11. **A repost with the same result in mind.** In 12 candidate pairs where the first post was a hit, the repost got a median 0.24 of the first run's views and a median 10.8x the era median, with a range of 1.1x to 35.1x (S3). The one verified same edit fell to 1.2x.
12. **rea-video auto labels.** Limit 8.
13. **Kallaway's face, voice and colours.** The host is on screen 82 to 100% of the time. That is his brand. Use your own host and your own brand's type and colour.
14. **View count as the goal of format 2.** The creator says the account is built for leads (4.8).

## 7. Rules for an automated content engine

The engine has two branches, one per format, because the two formats have different goals. Format 1 is built for reach. Format 2 is built for leads (4.8). Nothing in this section is a proven recipe. The ranges are what the dissected videos did, and the engine's job is to test them.

### 7.1 What can be templated

| Part | Why it is safe to template | Grade |
|---|---|---|
| Format 1 layout, cut rate, shot length, label style, caption style | Same in hits, baselines and likely-boosted posts (H4) | DISSECTION, 13 edits |
| Format 1 beat order and timing windows | Section 3.3; baselines meet most of them too | DISSECTION, 7 hits |
| Format 2 layout zones, text style, scene vocabulary, CTA end card | Same in hits and baseline (4.4 to 4.7) | DISSECTION, 4 reels |
| A topic ranking score (object or science story ranks higher; nothing is blocked) | Section 3.1 | CATALOGUE, EXPLORATORY, n=580 |
| Logging, variant assignment and the measurement plan | Sections 7.4 and 7.5 | design choice, not a finding |

### 7.2 What needs a person or a strong model

| Part | Why |
|---|---|
| Topic choice | 35 of 132 object-word posts still fall below their era median, and 22 posts at 50x or more have no object word (S2). The score ranks the field; it does not pick the winner. |
| Fact checking and sourcing | A template cannot verify a claim. This is one of the two hard checks. |
| The hook statement and the first picture | No template field captures them. SAT (34.0k views, 1.0x) and BRAIN (2.2M views, 56.7x) differ 64.7x in views. Their rhythm, caption and voice numbers are close (A:SAT). They also differ in topic, opening picture, full-frame face share (14% against 32%), music tempo (122 against 80 BPM) and sound-effect density (1.2 against 0.3 per 10 s). Two videos cannot say which difference made the gap. |
| Finding real footage | SAT had a concrete image (a car in a driveway) and showed it at 4.0 s, after a generic globe. Whether that cost views is untested (section 8, experiment 3). |
| The host's delivery | On screen 82 to 100% of the time. A synthetic host is untested here. |
| The format 2 example and the offer behind the keyword | The worked example differs between the hits and the one baseline (4.3). The offer is the likely driver of comment rate (4.8). Both are test variables. |
| Checking that the keyword fires the DM | The card and the voice use different word forms in two hits (4.8). A person must test the trigger before each post. |

### 7.3 Pre-post review from a rea-video breakdown

Run rea-video on the final export and read the reviewed fields, not the auto labels.

**Hard fails. Only these two block a post.**

1. **Factual accuracy.** Every claim in the script has a named source, and the picture shows what the line says.
2. **A working CTA and keyword trigger** (any post with a CTA; every format 2 reel). A test comment with each keyword form that appears on the end card or in the voice fires the DM, and the DM link works. Default until section 8, experiment 13 is answered: use one form in both places. His two top hits use two forms (4.8), so two forms are not a fail when both fire.

**Review prompts. These never block a post.** Each row gives the range seen in the dissected hits (S5) and the hits that sit outside it. A value outside the range is a note for the editor and a variable to log, not a failure. Several hits would fail these as gates.

| Prompt | Format 1: seen in the 7 hits | Format 2: seen in the 3 hits |
|---|---|---|
| `duration_s` | 46.5 to 93.6; production default 45 to 95; shorter cuts are test variants | 91.2 to 134.2 (baseline 76.5); no limit from the data |
| `time_to_first_cut_s` | 0.33 to 1.13 | first hard cut 3.04 to 4.75; not a lever |
| `shots_in_first_3s` | 3 to 5 | 1 to 2 |
| Subject visible early (review) | frame 1 in 4 of 7; inside 1 s in 6 of 7; SOUTHPARK 2.0 s | proof or the finished thing readable by 3 s (FORMATS; the baseline shows a blurred teaser) |
| `time_to_topic_clear_s` | 2.0 to 6.8, median 2.5 (SOUTHPARK 4.5, BRAIN 6.8) | 1.0 to 3.8 |
| First coded beat | 2.0 to 5.4 s, 2.8 to 8.9% of runtime | 5.8 to 30.0 s, 4.3 to 31.1% of runtime |
| Number of turns | 3 to 7 | 3 in each hit; 1 in the baseline |
| Turns before 40% of runtime | 1 to 5, median 2 (SOUTHPARK 1) | 1 to 2 (baseline 0) |
| Cut rate | `cuts_per_10s` 6.30 to 10.50 | hard cuts 1.75 to 2.09 per 10 s (baseline 2.35) |
| `median_shot_s` | 0.90 to 1.25 | 3.43 to 4.14 |
| Host on screen | visible 82 to 100%; full-frame face 17 to 33% | full-screen face 26.8 to 29.9%; speaker card in every graphic scene |
| `voice_wpm` | 193 to 224 | 207 to 228 (baseline 202) |
| `payoff_time_pct` | 56 to 86 | 66 to 83 |
| CTA | none in 7 of 7 | first ask at 91.8 to 92.8% (baseline 91.4%) |
| `ending` | opinion, question or hard stop | CTA, then one closing line |
| Hook form (script) | all 7 spoken hooks are statements; a question hook is untested | 2 of 3 hits open with a superlative promise; FORMATS opens with a news line |

Sitting inside every range does not predict a hit: the baseline SAT sits inside most of them.

### 7.4 What to measure after posting

Write down the primary outcome for each format before the first post and do not change it after seeing results.

**Both formats: log for every post**

- Post date and hour, and the age of the post at each reading. Read every post at the same fixed ages (for example 24 h, 7 days and 28 days). The catalogue has only end-state counts taken at mixed ages, so the right age is unknown; pick one for the primary outcome and keep it.
- Paid reach: whether the post was boosted or sponsored, the spend, and the paid share of reach from account insights. Keep paid posts out of all medians. Do not infer "boosted" from rates when the real tag exists.
- The variant labels of the post (topic class, hook form, opener, example type, offer, length band) and its time block (7.5).

**Format 1 (reach)**

1. **Primary outcome: views at the fixed age divided by your rolling median** (the median of your last 30 organic posts at the same age).
2. **Secondary signal: share rate** (shares divided by views). In the TikTok catalogue it goes with views (Spearman +0.37; 35% of posts at 1.0% or more reach 10x against 8% under 0.3%) (S2). It is measured after the audience is set, 35 of 120 hits sit below the median, and inside a candidate repost pair it does not pick the winner (10d). So record it and compare groups of posts on it. Do not read one post's share rate as a diagnosis. His median share rate rose from 0.41% (era A) to 0.65% (B) to 0.78% (C) (S1), so compare against your own recent median.
3. **Like rate** tracks views a little more closely (Spearman +0.52). Record it.
4. **Comment rate**: record it and do not optimise it (Spearman -0.30).

**Format 2 (leads)**

1. **Keyword delivery**: of the comments that contain the keyword, the share that received the DM. Check both the card form and the spoken form of the keyword.
2. **Opt-ins**: emails or sign-ups from the DM link, per post.
3. **Primary outcome: qualified leads or sales per post** (define "qualified" before the first post). If volume is too low to read, use opt-ins per post and say so in advance.
4. **Diagnosis only**: views against the month median, comment rate and follows. The Instagram catalogue has no share counts, and its comment rate measures the keyword offer (limit 5).

Kallaway says share rate is all that matters on the story account, and that the education account ranks emails first, followers second and views third (CREATOR, KM). The catalogue supports "share rate goes with views" and refutes "all" (2b, 10d). It cannot check the second claim, because it has no DM, email or sales data.

### 7.5 Decision rules and the learning loop

**Decision rules**

- **Compare groups of posts, never single posts.** Two runs of one verified edit landed 57.6x apart, and 23 candidate repost pairs differ by a median of 3.8x (S3).
- **Do not diagnose a miss from its rates.** The data cannot tell "unlucky reach" from "wrong topic" for one post, or for a few. A topic class changes rank only through a planned comparison (below).
- **Topic rank is a prior.** Start from the object and science signal (3.1). Keep a fixed share of slots (for example 1 in 4) for lower-ranked topics and hook forms, so the ranking can be proved wrong.
- **Reposts**: a repost is a new run with a wide range of outcomes (10e). Schedule reposts as an experiment (section 8, experiment 2), not from a forecast.
- **Do not tune the edit template from a single hit.** TERA-1 and TERA-2 show why.
- **Cross-posting**: results transfer weakly between platforms. Of 186 one-to-one title-matched TikTok and Shorts twins (from 580 organic TikToks and 315 Shorts), Spearman is +0.37 and 11 are 10x on both (49 on TikTok, 15 on Shorts). With exact title matches only: 92 twins, +0.39, 9 on both (28 and 10) (S3). These are title matches. The Shorts file has no durations, and NEYMAR shows a twin can be a different cut. Post everywhere and judge each platform against its own median.

**Learning loop (built into publishing)**

1. **Pre-register.** Before a test starts, write down the variable, its two variants, the primary outcome for the format (7.4), the number of ideas and the stopping date.
2. **One variable at a time, across independent ideas.** Assign variant A or B to different story ideas at random. Do not reuse one idea for both variants unless the test is a paired cut of the same video, and never count a repost as a new idea.
3. **Balanced time blocks.** Split the calendar into blocks (for example one week). Put the same number of A and B posts in each block, and rotate weekday and hour. This keeps era and month shifts out of the comparison.
4. **Read at a fixed post age**, with paid posts set apart.
5. **Analyse per block.** Compare A and B inside each block (a permutation test with labels shuffled inside blocks, as S2 and S4 now do), then combine. Plan for at least 10 ideas per variant; with reach this noisy, fewer will not show anything but a very large effect.
6. **Update one thing.** Move the variant into or out of the default template, or move a topic class up or down the ranking, and log the change with its evidence.

The first variables to test are listed in section 8.

### 7.6 Pipeline

```mermaid
flowchart TD
  A["Topic sourcing"] --> B["Rank by topic signal; nothing blocked"]
  B --> C["Person picks topic and checks facts"]
  C --> D["Assign the pre-registered variant and time block"]
  D --> E["Draft script from the format template"]
  E --> F["Record and edit"]
  F --> G["Review prompts; hard fails: facts, CTA trigger"]
  G --> H["Post; log paid reach, variant, block"]
  H --> I{"Format?"}
  I -->|"Format 1"| J["Reach vs rolling median at fixed age; share rate second"]
  I -->|"Format 2"| K["Keyword delivery, opt-ins, qualified leads"]
  J --> L["Compare variants per block; update ranking or template"]
  K --> L
```

## 8. Open questions and next experiments

Each experiment follows the learning loop in 7.5: variants across independent ideas, balanced time blocks, one pre-registered primary outcome, readings at a fixed post age.

| # | Question | Experiment | Measure |
|---|---|---|---|
| 1 | Does the object-topic lift hold on held-out stories and for a new account in another niche? | Freeze the word list in `scripts/title_tests.py` now. Score new posts with it before they go out. Post 10 object stories and 10 non-object stories with the same template, balanced inside weekly blocks. | Views against the rolling median per group; permutation test inside blocks. Share rate second. |
| 2 | Is there a repost penalty beyond regression, and does the wait matter? | Repost 10 past videos chosen at random (not only winners), unchanged, at a fixed gap; then 10 at a longer gap. Confirm each pair is the same file. | View ratio repost to original at the same post age, split by how the original did. |
| 3 | Does frame 1 matter? | Same video, two openings: the object in frame 1 against a face in frame 1. Needs 10 or more pairs, because two runs of one edit can differ several-fold (S3). | Views against the rolling median, paired. Share rate second. |
| 4 | Does a first cut under 1.13 s matter? | Same as 3 with first cut at 0.5 s against 1.6 s. | Same. |
| 5 | Format 2: does a running worked example lift leads or views? | 10 ideas with one, 10 with a new example per step, same offer and keyword, balanced blocks. | Qualified leads per post; views against the month median for diagnosis. |
| 6 | Format 2: does the superlative promise survive when ideas are not reused? Do news words and AI tool names lift? | 10 or more new ideas per opener (superlative, plain, news line), each idea used once. | Qualified leads per post; views against the month median. |
| 7 | Format 2: what does a comment become, and which offer type converts? | Log DMs, opt-ins and sales per keyword. Compare a training video, a tool or template and a database across independent ideas. | Comment to opt-in rate and qualified leads per post, by offer type. |
| 8 | Were any format 2 hits boosted? | Get reach split by source from account insights. Proxy screen in S4 found 3 suspects (De1qb_cRtbO, DdjPoBjuPBD, DfCoW_VRgNI), none dissected. They stay in the S4 tests. | Paid share of reach. |
| 9 | Is share rate early enough to act on? | Log share rate at 1 h, 24 h and 7 d for 30 posts. | Correlation of the 24 h share rate with 7 d views. |
| 10 | Are the dissection codes repeatable? | Define the beat types (stakes, twist, rehook, proof, open loop) in writing first. Then have a second reviewer code turns and share trigger blind to the result for all 17 edits. | Agreement rate. Needed before H2d, H3 and the "longest gap" row can be trusted. |
| 11 | Does a synthetic or off-screen host work in format 1? | Not testable from this data; every dissected video has the real host. | Views against the rolling median, against a matched host video. |
| 12 | Does the celebrity plus money story still work? | Only 14 catalogue rows, almost all 2023 (p = 0.099). Needs fresh posts. | Views against the rolling median. |
| 13 | Does the DM automation fire on both forms of a keyword? | Comment the card form and the spoken form ("hook" and "hooks") on a test reel. | DM received, yes or no, per form. Until this is known, use one form in both places. |
| 14 | Do shorter cuts work? | 10 ideas at 30 to 45 s against 10 at 60 to 75 s, balanced blocks. The catalogue has 6 of 45 hits at 30 to 45 s and too few posts under 30 s to say. | Views against the rolling median. |
| 15 | Do question hooks, first-person hooks or creator-tool topics work now? | One variable per test, 10 ideas per variant. The catalogue has no question caption in era C. | Views against the rolling median. Code the caption and the spoken hook apart. |
| 16 | Are the Shorts and TikTok twins the same cut? | Add durations to the Shorts catalogue and compare files for the title-matched twins. | Share of twins that are the same edit; rerun the twin correlation on those. |

## Audit response

GPT-6.2 Sol audited this file (`findings/SOL-AUDIT.md`). Each finding was checked against the scripts and the ANALYSIS files. All scripts were re-run after the fixes. One line per finding.

- **BLOCK 1 (share rate cannot diagnose a miss): fixed.** Both automatic diagnoses are removed (7.5). Share rate is a secondary signal for format 1 (7.4). The correlations now say which view measure they use: +0.37 / +0.52 / -0.30 with era-normalised views and +0.40 / +0.54 / -0.27 with raw views (S2; Sol got +0.53 and -0.28 before the 14-day cutoff).
- **BLOCK 2 (the topic gate would discard viable stories): fixed.** Topic is a ranking signal and nothing is blocked (3.1, 7.1, 7.5). Question captions hit as often as the rest (11 of 53 against 109 of 527, both 21%; S2). Question hooks, first-person hooks and creator-tool topics are test variants (section 8, experiment 15). Caption and spoken hook are coded apart.
- **BLOCK 3 (the craft checks fail the hits they came from): fixed.** 7.3 has two hard fails (factual accuracy; a working CTA and keyword trigger). Every range is a review prompt that lists the hits outside it. The 40% limit on the longest gap is removed (3.3).
- **BLOCK 4 (the pipeline drops format 2's conversion path): fixed.** 7.4 and 7.6 branch by format. Format 2 measures keyword delivery, opt-ins and qualified leads per post. The card and voice keyword mismatch (HOOKS "hook"/"hooks", FORMATS "Format"/"formats") is recorded in 4.8 and S5. The hard check is that every keyword form on the card or in the voice fires the DM. Whether his automation accepts both forms cannot be seen in the data (section 8, experiment 13).
- **BLOCK 5 (format 2 hook and offer rules outrun the evidence): fixed.** The superlative opener and the running example are test variants (4.1, 5.2, section 8). The "tool or template" rule is removed. 4.8 says comments are not conversions. Numbers on the rebuilt month medians: 3.83x against 1.00x, p = 0.0008, month-blocked p = 0.0014 (S4). On the old medians, built before the repost drop, my blocked p is 0.0050 (Sol: about 0.0065); S4 prints both, and the text no longer says the blocked result clears the corrected level.
- **BLOCK 6 (repost evidence is a range, not a 4x threshold): fixed.** The 4x cutoff, the sign test and the repost forecast are removed. Terafab is reported as the one verified same-edit pair; the other 23 are candidates (limit 1, H10, S3). Results now use the 10x hit definition: 12 pairs, repost median 10.8x, range 1.1x to 35.1x. Strict subset at 2x or more: 12 pairs, median 4.14x (Sol: 4.15x).
- **WARN 7 (the topic result is exploratory; the regex mislabels): fixed in the script and the text; held-out validation is not possible here.** The object regex has a word boundary: n=132, 4.93x against 0.71x; era C month-blocked p = 0.010 (Sol: about 0.012). "Scientist(s)" n=12 and literal "Scientists just" n=9 are reported apart. 15 of 38 "This company" captions lack an object word (Sol counted 12; S2 prints 15 with the fixed regex). The test family is 63 tests, level 0.00079. All word tests carry the EXPLORATORY label. Held-out validation is section 8, experiment 1.
- **WARN 8 (the paid filter is an inference): fixed.** The class is called "likely boosted" (limit 2). 14 of 32 match the sponsor pattern and 2 a strict disclosure pattern (S1). Sensitivity is printed: share-rate Spearman +0.19 with the class kept in (S2); news words without the paid-tagged reel p = 0.024 (S4). The 3 format 2 suspects stay in the S4 tests and this is stated (section 8, experiment 8). Source-of-reach data does not exist here; 7.4 logs it.
- **WARN 9 (post age and month medians): fixed in part.** The 14-day cutoff is applied: n=580, era C median 34.1k (S1). Month medians are rebuilt after the repost drop (S4). PYRAMID is no longer called an example of the pain pattern, and S4 prints which patterns each dissected reel matches. Fixed-age outcomes cannot be built from a catalogue with one reading per post; this is limit 12 and a logging rule in 7.4.
- **WARN 10 (the twin join is a title match): fixed in part.** S3 now matches one to one (best match first) and prints the denominators and the exact-title subset (92 twins, +0.39, 9 on both). The NEYMAR length difference is in the alias table. Matching by cut is not possible: the Shorts file has no durations (section 8, experiment 16).
- **WARN 11 (variables.csv mixes denominators and meanings): fixed.** `scripts/compile_variables.py` writes the organic era value to `x_median` (MESSI 500.0, BRAIN 56.7), keeps the old value in `x_all_median`, and adds `full_frame_face_share`, `host_visible_share` and a note column. `host_visible_share` counts picture-in-picture as visible. Two source lines disagree with their own layout tables and were left as they are, as ANALYSIS files are not mine to edit: A:TERA-1 says 72% visible while its layouts sum to 82% with picture-in-picture; A:HOME3D says "about 94%" in one place and 100% in another; A:SAT says "fully visible 78%" and leaves the circle inset out, while the host is on screen 100%.
- **WARN 12 (format 2 mixes swaps with cuts and CTA setup with the ask): fixed.** S5 stores hard cuts, in-shot swaps, method time, lead-in, end card and spoken keyword apart. First hard cut is 3.04 to 4.75 s, hard cuts are 1.75 to 2.09 per 10 s, the method is named at 3.0 to 5.5 s, and the first ask is at 91.8 to 92.8% (4.2, 4.3, 4.5).
- **WARN 13 (dissection verdicts claim more than was observed): fixed.** 9a is refuted as written (BRAIN 23 of 70 shots over 1.5 s). 9c uses medians for all four reels (FORMATS 0.6 s). H3 says the first-turn value mixes beat types and no longer supports "an early contrast line"; SAT's proof beat at 4.1 s is noted. 7.2 lists the SAT and BRAIN differences and assigns the gap to none of them.
- **WARN 14 (duration cutoff): fixed.** 45 to 95 s is a production default; shorter cuts are test variants (3.3, 7.3, section 8 experiment 14). S2 prints +0.03 for posts of 45 s or more (n=525; Sol: +0.025 on 527 before the cutoff), 6 of 45 at 30 to 45 s and the 26% bound.
- **WARN 15 (no way to learn what transfers): fixed.** 7.5 has a learning loop: pre-registered primary outcome per format, variants across independent ideas, balanced time blocks, fixed-age readings, logged paid reach. Section 8 experiments follow it.
- **NIT a (source and arithmetic drift): fixed, with one number rejected.** MESSI footage at 0.65 s is in 1b (6 of 7 inside 1 s). "74 keywords among the 151 reels with views" is in 4.8. Word counts are whitespace words (5.1); the format 2 example is now 234 words with the first ask at 91.9%. "Section 9" now points to section 8. Rejected: the BRAIN to SAT view ratio is not 56.2x. `accounts/tiktok-ranked.csv` has 2,200,000 and 34,000 views, which is 64.7x; the ratio of the x values is about 57 (7.2).
- **NIT b (palette thresholds): fixed.** 4.7 and the S6 docstring now state the luma-range limit of 28 per block, the mean-luma limits and that colour pixels are a share of all pixels in the cropped zone.
