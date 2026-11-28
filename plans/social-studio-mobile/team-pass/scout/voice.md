# Customer voice for Social Studio (Scout, MAD-34)

Author: Scout. Date: 2026-11-28. Mode: brownfield. The plan's `research/` covers videos, channels and tools; this file only adds what creators say about the film → cut → fix → post → learn loop.

## How to read this file

- Every quote is verbatim (spelling kept; "…" marks a cut). Each has the reviewer name or handle, the date Apple or HN shows for it, and a link.
- App Store reviews have no per-review web link. The link given is the app page (`APP`) and the public JSON feed the review came from (`FEED`). Open the feed, search for the handle. Raw copies are in `raw/appstore-reviews.json` and `raw/appstore-reviews-2.json`.
  - `FEED(id)` = `https://itunes.apple.com/us/rss/customerreviews/page=1/id=<id>/sortby=mostrecent/json` (pages 1 to 5; up to 50 reviews per page).
  - App ids: CapCut 1500855883, Edits 6738967378, Captions 1541407007, OpusClip 6743615403, Vizard 6748490660, Buffer 490474324, BIGVU 1124958568, VN 1343581380, Descript lookalike 6829472454. `APP` = `https://apps.apple.com/us/app/id<id>`.
- FACT = quote exists in the raw file. ASSUMPTION = my reading of what it means.
- Sample size is small and skewed: App Store reviewers who are angry or delighted, mostly the latest 250 per app (CapCut covers only 2026-11-19 to 2026-11-27 because it gets about 30 reviews a day). Nothing here is a rate. Treat each quote as one person.

## Not searched

| Source | Why |
|---|---|
| Reddit (r/NewTubers, r/CapCut, r/videography, r/PartneredYoutube) | `reddit.com` returns a block page to curl; WebSearch refuses the domain; last30days' keyless Reddit path returned 0 rows (`raw/l30-*.log`). |
| X / Twitter, TikTok, Instagram, Threads, LinkedIn, Bluesky, Pinterest, Perplexity | No key on this machine (names checked, values never read): AUTH_TOKEN, SCRAPECREATORS, BSKY, XAI, EXA, BRAVE, TAVILY, YOUTUBE, APIFY, OPENROUTER are all absent. Paid vendors (ScrapeCreators, Monid, TubeLab) are not allowed in this pass. |
| YouTube comments | last30days got tutorial videos only and transcript fetches hit HTTP 429 when run in parallel. Tutorials are not pain evidence; I used none. |
| Product Hunt, G2, Trustpilot, Capterra | Not tried. I found no free path in the time box. ASSUMPTION: they would add more "price" and "support" quotes, not more loop quotes. |
| Descript, Opus Clip, Postiz community forums and Discords | Not reachable without an account. |

Searched: Apple App Store reviews (9 apps), Hacker News (Algolia, since 2024-12, 12 queries, 179 rows), GitHub issues (Postiz).

## 1. Pains, by step of the loop

### 1.1 Film (teleprompter)

BIGVU is the one phone app built around the teleprompter. Its paying users report the teleprompter itself failing.

- "When trying to record videos and start at a new point within the script, the script jumps way far ahead and you can’t back up. It takes me hours to record a five minute script because I keep having to start over. Annoying enough that I’m looking for another Teleprompter app." Kallen1890, 2026-05-01. [APP](https://apps.apple.com/us/app/id1124958568) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1124958568/sortby=mostrecent/json)
- "I would thoroughly enjoy BigVu if it wasn’t for the teleprompter speed. It does whatever it wants. I click increase or decrease. It stays the same." Ahma Nerd, 2026-04-05. Same links.
- "Video kept freezing and not fully recording, terrible teleprompter system for presentations above 5 minutes." THUNDERTANK, 2026-05-07. Same links.
- "Every time I try to edit my script the app keeps on crashing. I can’t even shoot a video now." Dezo Rock1, 2026-01-27. Same links.
- "I’ve been using big view for the last seven months to make my content more cohesive using ChatGPT to write a script, refining it and then uploading it into the Teleprompter and recording my video in small 30 second takes did not incur an issue until recently…" JDubsArts, 2026-08-24. Same links. ASSUMPTION: this is Devin's exact flow (AI script → teleprompter → short takes), done by a real user. Plan §8 "take counter per line" matches it.
- "Wish you can use it offline." (waterfall, no network) Easy questions, 2025-09-21. Same links.
- "…the ability to use the teleprompter while recording a voiceover on a pre-recorded video. Many creators film first and then add audio later…" LaylaZ82, 2025-09-11. Same links.
- Captions' teleprompter sits behind the export paywall: "I spent considerable time recording and editing a video using Captions’ teleprompter, only to discover afterward that exporting my completed project required a paid subscription." we were wed, 2026-11-12. [APP](https://apps.apple.com/us/app/id1541407007) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1541407007/sortby=mostrecent/json)

### 1.2 First cut: silence, filler words, "AI does it for me"

- "The cut silence feature almost always fails to pick up the gaps and keeps throwing error saying no gaps were found. It wasn't like this even a few months ago!" shata122, 2026-11-20. Instagram Edits. [APP](https://apps.apple.com/us/app/id6738967378) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=6738967378/sortby=mostrecent/json)
- "Tried to cut silences, cut words instead. I had to edit my video in a different app, then import into Captions to add one of the filters…" Ruby Christine, 2026-06-16. Captions. Links in 1.1.
- "It COULD NOT remove pauses/silence, it was just deleting part of the video. … No auto AI on videos longer than 3 min." T K-L, 2026-10-07. Captions.
- "AI edit feature is very limited it will produce videos and if you don’t like how it turned out there’s very little possibility to fix it." Jmathers83, 2026-11-02. Captions.
- "…what I could simply accomplish by dragging a start or end of a clip or overlay, or manually adjusting text timing would be infinitely better than the loop you get in dealing with the AI chat. I’ve never been more frustrated with an app or an AI. Unsubscribed. Deleted." mclabop, 2026-09-28. Captions. ASSUMPTION: direct support for the plan's "fix by thumb, not by chat" (PLAN §8.4 touch-up).
- "The option to edit ONE WORD at a time is not editing. Basically it’s a use the clip they found as is, or don’t." AtlasAndArrows, 2026-08-05. OpusClip. [APP](https://apps.apple.com/us/app/id6743615403) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=6743615403/sortby=mostrecent/json)
- "The AI just does what it wants. No regard on what i want or can do to edit." Advait vasavada, 2026-11-02. Captions.
- "…the app doesn’t fully know what to do when nobody is talking…" pp t man, 2026-06-18. OpusClip.
- "I spent two hours trying to edit a video that would have taken 10 min on CapCut. … If you ‘leave the session’ you no longer have access to the information that was used to create the video. … short, one minute videos." Parkinoil, 2026-10-05. Captions.
- Descript (text-based editing) has no first-party iPhone app. The listing under that name is sold by an individual: "This isn’t the official Descript app. It’s a poorly made knockoff with stripped-down features and terrible performance." Novikov Vany, 2026-11-12. [APP](https://apps.apple.com/us/app/id6829472454) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=6829472454/sortby=mostrecent/json). Another: "Every click has a 2-second delay, and scrolling through a long transcript is choppy and painful." F1ona Hall, 2026-11-14. Same links.

### 1.3 Captions

- "The captions do not work it changes them and just stops showing them halfway through the video." Notron08, 2026-11-21. Edits. Links in 1.2.
- "Exporting with multiple captions doesn’t work. I auto-generated captions based on what I was saying and manually added some text overlays… the app neglects adding the text overlays to the final product." SomePersonYouDon'tKnow, 2026-11-22. Edits.
- "…there’s a bug that causes the captions to move to the incorrect position when cutting the video, so I have to reanalyze the auto captions every time I cut the video." RealFMoney, 2026-11-22. CapCut. [APP](https://apps.apple.com/us/app/id1500855883) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1500855883/sortby=mostrecent/json). ASSUMPTION: this is the exact bug PLAN risk 3/8 (caption re-time after a cut) guards against; no user quote contradicts the plan's "Mac draws the layout, phone paints it" choice.
- "…you can’t edit the words without messing up the timing of when the words ap…" DannyAtx123, 2026-11-08. Captions. "With every version “upgrade” the captions editing gets buggier and buggier."
- "The timing is so frequently off and the words often wrong that it gets frustrating." Mmitch1:, 2026-11-16. Captions.
- "Lacks the technology to appropriately transcribe your text, and even edited text won’t show up on video." fullheadofsteam, 2026-10-20. OpusClip.
- "If you have a heavy accent or speak a language other than English, good luck. The transcription accuracy drops to about 50%." Nick Jokey, 2026-11-16. Descript lookalike.

### 1.4 Fix by thumb, and losing work

- "I will go through the process of cutting my videos to the frames I want them and when I hit next… it just sits there and loads. If I try to save for later it sits there and is stuck in save mode and then if you exit out all your progress is lost." Jaimee 👑, 2026-11-25. CapCut.
- "I worked for hours, and then I clicked off the app and it said it saved then when i went back on it the whole thing I just worked on was deleted!!" Leenalaverne, 2026-10-09. Edits.
- "Every time I split and try to delete the part i dont want, the app will freeze!! … ESPECIALLY with something i’m PAYING FOR" Jerrbear1995, 2026-11-21. CapCut.
- "…audio will become layered and I just now lost my audio because it merged on itself and I cant undo it." Ronnie LandL, 2026-10-25. Edits. ASSUMPTION: undo that always works is a real selling point; the plan has undo/redo in phase 2.
- "Since the last update, the app crashes constantly… I’ve lost hours of editing progress three times this week." SophieLin9472, 2026-11-13. Descript lookalike.
- BIGVU (script and recordings lost): "Every time I try to use it it keeps freezing and then closing. I can’t even get through 10 seconds let alone in one minute video." assfasfhjvfruvbihdxjnvb, 2026-07-12.
- "…every time I exit the VN Editor app, it decides to unedit the video back to the previous version. You got to bring back the save button." Ricky Borrows, 2026-10-06. VN. [APP](https://apps.apple.com/us/app/id1343581380) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1343581380/sortby=mostrecent/json)

### 1.5 Post / schedule

- "With the last update there is no longer a scheduler/post button to set up posting. I have to save as a draft and then manually go to each account one by one." nanaki0888, 2026-11-05. Buffer. [APP](https://apps.apple.com/us/app/id490474324) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=490474324/sortby=mostrecent/json)
- "…they removed the full calendar view on the app so you can’t see what days you have posts scheduled." marf vader, 2026-08-15. Buffer.
- "…the new update… you have to tap around like 8x more to do the same task. I’m literally going to switch platforms if it’s going to take this long to schedule every time now." guacamolly222, 2026-08-25. Buffer.
- "I’m just a one man show… I don’t need a calendar to prompt me if I can do that myself on a daily basis." Mcorubberleather, 2026-06-17. Buffer. ASSUMPTION: one-person creators may find the plan's Schedule screen is not needed; this matches Rick's cut A (`01-essence.md` §4).
- "…I still have to go through all the hassle of creating "apps" for the platforms I want to post on. ALso, with X I probably have to pay for the API too (?)." XCSme, 2025-07-15. Postiz self-hosting. [HN](https://news.ycombinator.com/item?id=44571304)
- "…here's a completely open source one that you have to spend a lot of time configuring API keys for, but then it just works… What makes it difficult is all of the quirks you have to acco…" input_sh, 2026-03-23. [HN](https://news.ycombinator.com/item?id=47487465)
- Postiz open issues on 2026-11-28 are about platform approval and tokens, not the editor: "TikTok: connection fails because video.list can no longer be added to new TikTok apps (NotEnoughScopes)" (2026-11-06, #2383); "Instagram (Standalone and Facebook Business) can't connect with newly created Meta apps" (2026-10-29, #2350); "LinkedIn Page cannot be connected on apps with the Community Management API" (2026-11-09, #2400). [issues list](https://github.com/gitroomhq/postiz-app/issues). FACT: `gh issue list -R gitroomhq/postiz-app --state open` on 2026-11-28 returned 129 open issues; the newest 60 are in `raw/postiz-issues-2026-11-28.json`.
- "…exporting it to my camera roll or conveniently straight to instagram and its not downloading with the text or photos i edited in" bsan943, 2026-11-10. Edits.

### 1.6 Memory / learning ("it should know what I do every time")

I searched all 9 review sets for "remember", "default", "preset", "same style", "every time I" and similar. **There is no review that asks an app to learn from the user's edits.** The nearest:

- "Posting action is set by default to "next available" I always "post now". I wish there was a way to set the default to one's preference. The extra steps to change it each time is a real drag." Cams aree, 2026-08-17. Buffer. [APP](https://apps.apple.com/us/app/id490474324) · [FEED](https://itunes.apple.com/us/rss/customerreviews/page=1/id=490474324/sortby=mostrecent/json)
- "Recently we cant find the same template font twice… so now in my content there is 10 text writings in 10 different font and template" Maryem. BA26, 2026-11-25. CapCut.
- "The AI just does what it wants. No regard on what i want…" (see 1.2). The pain is that the AI ignores the user's taste.
- "Used to be the best one. Now they push you to the AI tools to charge more money. The simple *paid* version is not as good as it was…" Avital Drabkin, 2026-11-14. Captions.

ASSUMPTION: "learn your defaults from your fixes" is a promise nobody makes today, so no one asks for it. That fits the plan's bet but is not evidence that creators want it. Rick's phase-0 sheet (rate the first cut of nine real clips) and the three real videos Devin films are the real test.

## 2. Switching reasons

Moves away from CapCut, mostly because of price:

- "I used to use CapCut for editing, but after finding VN I never wanted to go back to it! … it has a free feature where I can blur out faces… Plus, it’s FREE!" ChunKIPop, 2026-11-11. VN.
- "compared to CapCut, VM really doesn’t try to push buying the subscription all in your face. I tried the end because I was using Instagram Edits and it was handling the quality horribly and I was sick and tired of CapCut pushing me to buy the subscription…" Maxxokookooboi, 2026-11-03. VN.
- "I switched from capcut to this app and realized capcut is money hungry…" OMGMYBALLS, 2026-10-06. VN.
- "I switched from CapCut to Edits but I love to use it on the iPad and it ‘s not that good, there are a few bugs" Hungandy, 2026-10-20. Edits.
- "So much better than its competitor - CapCut. However, with a recent update I’ve been having issues with captions…" Drewdawilk, 2026-10-30. Edits.
- "Recently the app has been refusing to export my videos sadly I have to switch apps now" 6);$)?(, 2026-11-20. CapCut.
- "I started using this app and stopped using a different teleprompter because I heard good things about this one but now we’re here." Dezo Rock1, 2026-01-27. BIGVU.

Moves toward CapCut (the default fallback):

- "The editing side of things is sub par to CapCut. So if the only use is the teleprompter, but then being held to the watermark tos and you want me to pay $60-100 you’re nuts." Patrickrob87, 2025-10-29. BIGVU.
- "It’s all fake, it doesn’t work. … CapCut is way better. The ads lie." 25168472518f, 2026-08-31. Captions.

Leaves because of AI added to the main flow:

- "Last time I used this app it was a simple teleprompter, now it’s full of a bunch of AI slop options that don’t look good and are surely training some AI somewhere with footage of your face." Bethysue382, 2026-03-23. BIGVU.
- "AI has been introduced in the main workflow and they have destroyed the app. … Shocking how the app has gone downhill" Advait vasavada, 2026-11-02. Captions.
- "They’re trying so hard to compete with AI video editing companies that they’ve completely ignored the reason most of the users download the app—for captions editing." DannyAtx123, 2026-11-08. Captions.

Leaves because of billing and support (many, same shape):

- "I canceled my subscription and they still charged me $29 for the months afterwards !" Swooshy baby, 2026-10-10. Captions.
- "I have had so much trouble canceling my subscription that I went ahead and canceled my debit card." Ads and that’s it., 2026-07-30. Captions.
- "I will be canceling as soon as I finish this project." BizAvJets, 2026-09-25. Captions.
- "…it has been glitchy and AI customer service is terrible and it never fixed before I let it run out a week ago. I used to recommend it to EVERYONE…" Rubi G, 2026-07-19. BIGVU.
- "I have an OpusClip subscription and just downloaded the app… I don’t think we’ll be renewing after finding the app doesn’t work" AtlasAndArrows, 2026-08-05. OpusClip.
- "I’m literally going to switch platforms…" guacamolly222, 2026-08-25. Buffer.

## 3. What people pay for

Rule: a quote is here only if it states an amount or shows a paid action. A complaint about price alone is in section 2 or 4.

| Amount or action | Quote | Who, date, app |
|---|---|---|
| $140 | "I spent $140 on this app and are very disappointed." | dixie and addie, 2026-10-22, BIGVU |
| $100, 7-day sub | "I’ve been subscribed to this app for 7 days… I wasted $100 on app that constantly glitches" | WellHelloThere2027, 2026-02-24, BIGVU |
| Max plan with AI feature | "I’ve opted into the max account with the AI feature." (praise; support was fast) | Linda-in-Reno, 2025-12-19, BIGVU |
| $25, several months | "I've been charged $25 for several months" | Envoxus, 2026-06-24, Captions |
| $24.99 | "The worst 24.99 that I have ever spent the AI refused to spell my name correctly…" | Sequoya, 2026-06-22, Captions |
| $24.99 a month, 7 months | "I was charged 24.99 /mo for 7 months" | BonnieBG, 2026-07-30, Captions |
| $70 | "Such a waste of $70 !" | Mahsarafia, 2026-08-10, Captions |
| $25, then $70 | "$25 Bought me 2.5 Minutes of video… to finish my project now costing me $70 for one month." | BizAvJets, 2026-09-25, Captions |
| 550 credits a month | "It’s an automatic charge for 550 credits a month" | J-Pav, 2026-06-09, Captions |
| $15 vs $30 a month | "I’D RATHER PAY $15 A MONTH INSTEAD OF $30 A MONTH." (5-star; loves auto trim, auto captions, templates) | DorianOnDeck, 2026-10-19, Captions |
| About $15, charged $35 | "Tried paying for a standard subscription which costs around 15, ended up paying 35" | its wtv21, 2026-08-29, OpusClip |
| Paid to remove watermark | "I paid a subscription so that the watermark could be removed." | Myomenigeal, 2026-07-12, OpusClip |
| Paid sub, then app | "I have an OpusClip subscription and just downloaded the app…" | AtlasAndArrows, 2026-08-05, OpusClip |
| $10 if better | "…way overpriced I would price it currently $5 a month but if you make the editing higher quality I would pay $10" (conditional) | pp t man, 2026-06-18, OpusClip |
| 5,000 credits | "Yesterday I spent about 5000 credits and didn’t get one video finished." | matthew sayers, 2026-11-25, CapCut |
| Membership and credits | "Pay for membership and/or credits, use the credits on the videos, it won’t make the video, and doesn’t return the credits…" | SheepFarmer83, 2026-11-20, CapCut |
| Will buy yearly | "Going to buy the full yearly version for sure." (5-star) | Mydasofkme, 2026-06-28, OpusClip |
| $40 for 3 clips | "[For Hire] Same-day CapCut ×3 vertical clips — $40 prepaid" (a seller's offer, not a purchase; shows an asking price for cut-by-hand work) | builderpromptpa, 2026-09-30, [HN](https://news.ycombinator.com/item?id=49903109) |

ASSUMPTION: reviewers who write about money are mostly the unhappy ones, so this table over-represents refunds. Its safe reading: creators do pay $15 to $30 a month for captions, auto trim and AI cut; they do not pay for AI that burns credits and fails.

## 4. Price and billing pain (no amount, for context)

- "Used to be a mostly free app with tons of transitions available but now most are locked behind a paywall." EveStarrX, 2026-11-21. CapCut.
- "The templates are often locked and you can’t tell until you’ve already made a video, and then all of a sudden it’s like, oh, you have to pay this much money to get this video to post…" Checa cheese, 2026-11-26. CapCut.
- "It also uses your videos and photos for training AI models per their terms of service, so be warned of your loss of privacy." Kermit_Pyromaniac, 2026-11-26. CapCut. ASSUMPTION: the plan keeps footage on Devin's devices (PLAN §5, `constraints.md` access row). That is a selling point, not just a rule.
- "it sucks that you have to pay for it… just don’t got money to clip like this until I start making money so I wouldn’t really recommend it until you have decent money that you could spend 30 a month" Duramax061410, 2026-09-29. Vizard. [APP](https://apps.apple.com/us/app/id6748490660)
- "If you pay for pro subscription on your phone you have to pay AGAIN on desktop…" GiganticFrogBoy, 2026-11-08. VN.
- "…the watermark… being held to the watermark tos and you want me to pay $60-100 you’re nuts." Patrickrob87, 2025-10-29. BIGVU.

## 5. Words people use

Short list; these are the words in the quotes above, not my words. Use them in Reel's copy.

| Word or phrase | Where it shows up | Note |
|---|---|---|
| "cut silence", "gaps", "pauses/silence", "dead space" | Edits, Captions, auto-edit (GitHub) | Users say silence, not "filler" or "dead air". |
| "auto captions", "captions" (almost never "subtitles") | all apps | "Subtitles" appears in VN and Vizard listings, not in user quotes. |
| "teleprompter", "script", "takes" | BIGVU, Captions | "Take" is the unit people use ("small 30 second takes"). |
| "credits" | CapCut, Captions, OpusClip | Always a complaint: credits burn on failures. |
| "AI slop", "slop" | BIGVU, Captions | Also "AI customer service". Avoid sounding like slop. |
| "export", "watermark" | CapCut, BIGVU, Edits | Export is the moment paywalls hit. |
| "lost my project", "progress is lost" | CapCut, Edits, Descript lookalike | Save and undo are trust words. |
| "used to be great" / "used to be" | CapCut, BIGVU, Captions, Edits | Count in the 250 latest reviews (regex "used to be/love/recommend/…" or "it was great/good"): CapCut 11, BIGVU 7, Captions 4, Edits 3, VN 2, OpusClip 0. People feel the app got worse. |
| "money hungry", "nickel and dime", "locked behind" | CapCut | Price anger words. |
| "scam" | Captions (many), OpusClip | Tied to cancel and refund. |
| "trial reel", "post now", "next available" | Buffer, auto-edit | Post-timing words. |
| "faceless", "UGC", "hook" | VN, HN | "Hook" is the word for the first seconds of a video. |

## 6. Counts behind the claims (so a reader can check)

Raw review sets (`raw/appstore-reviews*.json`): CapCut 250 (2026-11-19 to 2026-11-27), Edits 250 (2026-10-03 to 2026-11-26), Captions 250 (2026-06-07 to 2026-11-25), OpusClip 250 (2026-03-01 to 2026-11-26), BIGVU 250 (2025-04-10 to 2026-11-23), VN 250 (2026-09-01 to 2026-11-26), Buffer 250 (2021-08-17 to 2026-11-16), Vizard 24, Descript lookalike 10. HN: `raw/hn-raw.json`, 179 rows. The HN set was thin: only about five usable lines, because HN rarely discusses these apps' pain.
