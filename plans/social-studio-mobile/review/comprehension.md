# Comprehension review: Social Studio mobile PLAN.md

Reviewer: Comprehension Goldfish, cold read, 2026-11-28. Only PLAN.md was read.

## What this proposes (paraphrase)

An iPhone app (SwiftUI) lets Devin film with a teleprompter, get a fast draft cut from a Mac, touch it up by thumb or by talking to one agent ("Producer"), schedule it to a fake feed, and learn from his own edits. The phone films and previews; a Python service on the Mac (`studio-bridge`, over Tailscale) transcribes, picks takes, cuts and renders a master using a private worktree of the existing marketing engine. Edits are one append-only list shared by thumb and agent, so the difference between the agent's cut and Devin's fix becomes the learning signal. Posting is simulated; real signals (thumb diffs, public creator numbers, Devin's ratings) rank above made-up metrics. Work runs in phase 0 plus five phases, each ending in an iPhone demo, with a long section 13 of extra v1 items from later research.

## How the existing system works, per this document

The engine already has cut, intel, plan, script, measure, learn, judge and gate parts, with CLI commands, `edl-v1` (float seconds) and `blocks.json`. A full engine cut takes 12 to 34 minutes, mostly HyperFrames render and QC, so a fast "draft" path skips the render and the phone draws captions itself. Engine data on disk (26 creators, 136 outliers, 145 hooks, 99 trends, 66 calendar rows, 24 rehearsal posts, 91 rated reference videos) feeds Discover and Plan. The engine has fixed "truth rules" and safe ranges that no agent may change. A learning loop with proposed and active rules exists (`feedback.py`).

## Findings

Critique only. Order: BLOCK, WARN, NIT.

### BLOCK

**B1. Section 1 "Done means" cannot be met under section 9.**
Quote: "the next day's script shows a rule the app learned from that edit" (s1) versus "When the same kind of diff appears in three of the last four videos, Analyst writes a change" (9.1) and "after three videos with the same kind of trim" (phase 5 demo).
Problem: one edit cannot produce a learned rule. The goal and the mechanism disagree, so the reader does not know when the prototype is finished.
Rewrite: "Done means: Devin films, gets a captioned first cut in under one minute, fixes it, schedules it, sees it land in the feed. After three such videos with the same kind of fix, the next script or cut shows a learned rule with a Revert button."

**B2. Sections 8 and 10 are stale, and section 13 is a third place that changes them. There is no single v1 list, and the days do not add up.**
Quote: "Sections 8 and 10 were written before this research. This table is the delta, and it adds about two days (15 rough days in all)."
Problem: section 10 sums to 13 working days plus half a day for phase 0 (13.5). "About two days" gives 15.5, said as "15". The phase ranges (days 7 to 8 for phase 3, and so on) were not changed, yet phase 3 now gains about a dozen items (hook builder, three-question check, no-repeat check, hook bank, SEEN/INFERRED pill, baseline, spike chip, comments per view, travels badge, linter, 3-turn review loop, NEW slot) and still has two days. The reader cannot tell which phase grows. The screen tables in section 8 also lack items that section 13 calls v1 (hook builder, eyes-closed and sound-off buttons, scoreboard, two toggles, pills and chips).
Rewrite: merge section 13's v1 rows into sections 8 and 10, change the day ranges (for example phase 3 to days 7 to 10), and keep section 13 as a short "why" list with only v2 and cut rows. Or add one table: phase, old days, new days, total.

**B3. The v1 learning loop is told two ways about writing rules.**
Quote: "under 30 posts, the loop says 'not tuned' and changes no writing rule. Thumb-diff learning does not wait for this." (13.3) versus tier 2 "New or retired writing rules for Director and Editor ... Proposed as a card" and 9.1 step 4 "Director caps tomorrow's hook at five words" (9.1, 9.2).
Problem: a hook cap is a writing rule. With zero real posts, the "under 30 posts" rule would block it. The reader cannot tell which changes are allowed in the prototype.
Rewrite: "The under-30-posts rule blocks only rules learned from post results. Rules learned from thumb diffs are allowed from day one, with the tiers in 9.2."

### WARN

**W1. Time target for the first cut has two different starting points.**
Quote: "under one minute" (s1); "Target: under 60 s from Done to playback" (phase 1); "under 60 s after upload ends for a 60 s clip" (5.3); "Pass: under 30 s" (risk 1).
Problem: "from Done" includes the upload (65 MB for 29 s, so about 130 MB for 60 s); "after upload ends" does not. These can differ by a minute or more. Risk 1's 30 s is for the engine steps only, which is not obvious.
Rewrite: pick one: "Target: under 60 s from the Done tap to playback, upload included, on home Wi-Fi. Engine steps alone must take under 30 s (risk 1)." Or say the upload is excluded everywhere.

**W2. Wrong cross-reference for the judge test.**
Quote: "It stays off for any model family that fails the calibration test in section 9." (13.1).
Problem: the test is in section 11, risk 6. Section 9 only points there.
Rewrite: "fails the test in section 11, risk 6."

**W3. Judge: "v2" in some places and "v1" in others.**
Quote: "Judge panel (v2)" (9, 8.6); "Three-question hook check ... scored by Jev with a probability" and "Bounded review loop ... scored by Jev" marked v1 (13.2, 13.3). Section 7 says Director runs on Opus and lists Jev only under Analyst.
Problem: the reader sees "judge" deferred and "Jev scoring" shipped in v1, and does not know if they are the same thing or share the calibration gate. Section 7 also says "All models run through the subscription command lines", but Jev is a separate API tool and is not in that list.
Rewrite: add one line: "v1 uses Jev only on script text (hook check, review loop). The v2 judge panel scores finished cuts and needs the risk 6 test." Add Jev to the Director row and to the model-lane sentence.

**W4. Caption style: "the one caption style" and "a caption-style toggle".**
Quote: "Key-word box captions ... **v1** as the one caption style" and "two fixed toggles in Touch-up, caption style and pace" (13.1); 8.4 v2 "Caption style picker"; 6.3 v1 "Turn captions on or off. Change the recipe."
Problem: with one style, what does the toggle switch? "Recipe" is also undefined (see U1), and the timeline shows `"style": "daily"` on word captions, which looks like a style name.
Rewrite: "Touch-up v1 has two toggles: captions on or off, and pace (tight, normal, loose). One caption style ships in v1 (key-word box). The picker is v2." Define recipe.

**W5. Per-post numbers: two different field lists, and the build phase disagrees.**
Quote: "Simulated numbers per post (views, hold rate, lift against the trailing ten)" (8.6) versus "Simulated numbers use shares, saves, hold rate and non-follower reach. Likes are not the lead number." (13.1, phase 4 row). Section 10 puts the simulated-metrics generator in phase 5; section 13 puts the fields in phase 4.
Problem: views and lift against "the trailing ten" are not in the new list; the generator is built in a different phase than the scoreboard that shows it.
Rewrite: one field list in 8.6 ("shares, saves, hold rate, non-follower reach, views, lift against the trailing ten") and one phase (the scoreboard in phase 4 with fixed stub numbers, the generator in phase 5, or both in phase 5).

**W6. Hook classification has three names and no definition.**
Quote: "hook class" (8.2), "`HOOK_TYPES`" and "`hook_format` as a second field next to the engine's 8 `HOOK_TYPES`" (13.3), "four formats" (13.3).
Problem: a reader cannot tell if hook class equals HOOK_TYPES (8 values) or hook_format (4 values), or what "Discover filters by it" filters on once both exist.
Rewrite: "Hook class is the engine's 8 HOOK_TYPES. Hook format is the new 4-value field (problem, list, contrarian, secret reveal). Discover filters by both."

**W7. `GET /brand` is not in the endpoint table, and uses a different path style.**
Quote: "`GET /brand`" (13 table, 13.1) versus every endpoint in 5.2 under `/v1/`.
Problem: the table of endpoints claims to list the bridge. Other new items (playhead time on Producer notes, scoreboard, hook builder, review loop) also add API but no endpoint rows.
Rewrite: add `GET /v1/brand` and the other new endpoints to 5.2, or say "section 5.2 lists the endpoints; section 13 items add `GET /v1/brand` and ...".

**W8. Where Devin's LOVE/LIKE/SKIP rating happens is not in any screen.**
Quote: "Devin's rating of his own posts in the Feed: LOVE, LIKE, SKIP." (9, rank 3); scoreboard row has "LOVE, LIKE or SKIP" (13.2). Feed v1 in 8.5 lists swipe player and demo clock only.
Problem: a rank-3 "real" signal has no UI and no stated effect on any change in 9.2.
Rewrite: add "Rate each post LOVE, LIKE or SKIP after it lands" to 8.5 Feed v1, and say in 9.2 which tier uses it.

**W9. Outlier numbers read like a conflict.**
Quote: "26 creators, 136 outliers" (8.2) and "nine channels, 45 outliers" (13). Thresholds: "2x notable, 10x exceptional" versus "3x and 8x" (13.2).
Problem: no sentence says the 9 channels are a separate study and not the watchlist. The decision to keep 2x and 10x is clear, but "checked against this rule in phase 3" has no pass condition.
Rewrite: "The channel study (9 channels, 45 videos) is a separate sample and does not change the engine data (26 creators, 136 outliers)." Add "Pass: the baseline rule reproduces the engine's flags on at least 90% of the 136."

**W10. The `SCOPE.md` dependency.**
Quote: "Read first: ... SCOPE.md. It sets the rules for this prototype and wins over this file."
Problem: a plan that loses to a file the reader must open first, with no summary of those rules, forces a context switch before section 1. Section 12's "Product would have to" column also assumes a product/prototype split that only SCOPE.md explains.
Rewrite: add two lines under it: "Rules in SCOPE.md that matter here: <1>, <2>." and say what "Product would have to" means.

### NIT

**N1. Count of phases.** s2 "Five phases" and s3 "Five" versus section 10 with Phase 0 to Phase 5 (six headings). Rewrite: "Phase 0 (checks) and five build phases."

**N2. Timeline example is out of range.** `sources` has `duration: 3460800` (28.8 s) but clip `c1` has `in: 4748000` (39.6 s) and word w12 starts at 4748000. Rewrite: use in/out values under 3460800, for example in 748000, out 800000. Overlay `o2` also lacks `start` and `end`; say if that means "whole video".

**N3. Section 14 is a placeholder** ("Section filled in after the Goldfish review"), yet section 1 and the intro cite the review round as done. Fine for now; fill before the owner reads.

**N4. Offline thumb edits "sync later" (5.4)** with a per-project write lock but no stated rule if the Mac changed the timeline meanwhile. Rewrite: "The ops list is append-only and the phone sends ops with `parent_op_id`; if the parent is out of date, the bridge rebases them or asks Devin."

**N5. Key-word picker runs in two renderers.** 13.1 says the key word is "the longest word that is not a stop word, and a number always wins", and 5.3 says SwiftUI and HyperFrames draw captions separately. The plan does not say which side picks it, or that both use the same list. Rewrite: "The bridge picks the key word and writes it into `timeline-v1`; both renderers only draw it."

**N6. Repeats.** Section 2 and section 3 restate each other; section 10 phase demos repeat section 8 per screen; 13.1 tables repeat the v1/v2 labels of 8. The merge in B2 removes most of this.

**N7. Mixed ordering in section 13 intro table.** The "All" row ("Scraped text is data...") is a rule, not a phase item, and sits in a phase table. Move it to a "Rules" line.

### Terms used before they are defined, or never defined

- **recipe** (6.1 JSON, 6.3, 9.2): used in the timeline and tier 1 weights, never explained. Most important gap.
- **take**, **line**: line = one script line; take = one filmed attempt. Only inferable from the Film screen (8.3).
- **hook class**, **hook_format**, **HOOK_TYPES**: see W6.
- **HyperFrames**: first used in section 4 as the render and caption tool; never defined (the borrowed table says "see its repo").
- **Producer / Scout / Director / Editor / Analyst**: defined in section 7, but Producer and "Producer bar" appear in sections 2, 3, 5 first. Fine, small.
- **Jev**: first in section 7 ("Jev for scoring and ranking"); not defined. Also "judge panel".
- **outlier**, **hook bank**, **pillar** ("pillar mix", "content pillar", 8.5 and 9.2): not defined.
- **lift**, **hold rate**, **trailing ten**: metric words, undefined.
- **demo clock**, **sandbox feed**, **rehearsal posts** (`data/_rehearsal`): the demo clock is described by its +24 h button only.
- **truth rules**, **word-safe rules**: named in 6.1 and 9.2; "word-safe" is explained once ("no cut in the middle of a word, and no cut that drops a 'not'"), "truth rules" only by example.
- **APE SHIP**: shared design tokens and card types, but never says what it is.
- **`treg`, `rea-growth`, `doomscroll`, `TubeLab`, `Monid`, `ScrapeCreators`, `Postiz`**: names in 8.2, 13.3 with no one-line meaning.
- **edl-v1, blocks.json**: used in 4 and 6.1; the plan says what the bridge does with them but not what they hold.
- **"Live Activity"**: an iOS term; fine.

### Places I had to re-read

1. Section 3 table, rows "Edit model" and "Stand-in for metrics": the Sol/Neon/Chosen columns mix a decision and a reason, and "Stand-in for metrics" is not the name used later (9).
2. Section 5.3 versus 5.2: "two cut paths" and "`POST /draft`, `POST /master`" are the same idea in two forms; the DRAFT chip story took two reads.
3. Section 9 rank table versus 9.2 tiers: rank (how real) and tier (how automatic) are two scales; the reader must keep both.
4. Section 13 intro table versus 13.1 to 13.3: the same item appears in the phase table and again with a longer note.
5. 13.3 "Your own posts: top quarter against bottom half ... needs 20 posts. ... under 30 posts" : 20 and 30 in the same row.

## Five-sentence summary: what I think will be built, and in what order

1. I think you will build a native SwiftUI iPhone app plus a Python service on the Mac (`studio-bridge`) over Tailscale, using a private copy of your existing marketing engine for the cutting.
2. First comes half a day of checks (upload resume, engine steps callable, draft speed), then phase 1: film with a teleprompter, upload, and play a captioned draft cut drawn on the phone.
3. Phase 2 adds thumb editing (word strip, trims, take swap), one edit list shared with the Producer agent, and the Mac-rendered master; phase 3 adds Discover, campaigns and scripts with the hook tools from section 13.
4. Phase 4 adds approval bound to the exact video bytes, scheduling and a fake feed with a demo clock; phase 5 adds the learning loop that turns repeated thumb edits into automatic or proposed changes you can revert.
5. I think it takes about 15 working days, but I cannot tell from the plan which phases absorbed the two extra days, and I do not know if the "learned rule" in the done test appears after one edit or after three videos.
