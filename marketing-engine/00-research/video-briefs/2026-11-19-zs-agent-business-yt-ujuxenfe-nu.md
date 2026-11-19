# Research brief: "AI Agents are too good at marketing now"

Note on fidelity: the transcript is auto-captions. Product names are phonetic and some are uncertain (flagged "(ASR?)"). Nothing below is added from outside the transcript except where marked "[my gloss]".

## Source
- Title: AI Agents are too good at marketing now
- Channel / host: Greg Isenberg (The Startup Ideas Podcast)
- Guest: Cody Schneider (founder of Graft, graft.com; "marketing engineering cloud"; says he has done this 10 years)
- URL: https://www.youtube.com/watch?v=uJuxenfe-NU
- Duration: 52:00. Transcript: /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/yt/uJuxenfe-NU.txt (captions, no frames)
- Read: 2026-11-19, full transcript (deduped captions).
- Scope warning: the episode shows paid ads only (static ads, AI avatar UGC ads, Facebook/Google ads). It does NOT show build-in-public video, AEO/SEO, or email. Cold email and SEO are only offered as a future episode (50:50).
- Disclosure: the guest sells Graft and pitches it throughout (19:34, 49:42-50:23, 51:16). Greg says he is not affiliated (20:14).

## TL;DR
Schneider argues marketing is now "code and tokens": a coding agent (Claude Code or "Grokbot") does the designer, UGC creator, editor and media-buyer work if you give it three things: a data warehouse of your business data (Airbyte to ClickHouse), write-only platform API tokens, and a set of paid tool APIs (image, video, voice, transcription, LLM, lead data). He demos a `/static-ads` skill (brand URL in, five concepts and ad images out) and a `/ugc` skill (script to voice clone to Seedance avatar video, edited by the agent) at roughly $4-5 per UGC ad versus about $500 by hand. Quality gates are mostly described, not built (frame-by-frame vision review is "something we probably need to build"). Treat cost and performance numbers as the vendor's own claims.

## Key claims
- 00:01-00:43 (intro, Greg): this is a masterclass on workflows and skill files with Claude Code and Grokbot; skill files are "in the description".
- 05:11 "All marketing is now just code. It's just software and tokens." Designer, UGC creator, video editor and motion designer work becomes agent work.
- 05:46-06:52 Agents can now edit a 90-minute podcast in one shot with a tool called "Mirage Tesseract" (ASR?): cut silence and bad takes, show screen, active-speaker identification. Schneider did not expect this "this year".
- 07:25 Agents need an "environment" (the "petri dish"): (1) business data, (2) tools (API calls to image, video, scraping), (3) access to ad platforms and CMS to publish.
- 09:51-10:27 Do not let agents query ad APIs for reads. Build a pipeline plus warehouse; otherwise context floods, the agent hallucinates, or it writes its own local DB with duplicates.
- 11:53-12:27 One warehouse across ad platform, Google Analytics, HubSpot, "post-dog" (PostHog? ASR?) and payment processor lets you tie an ad to revenue and to customer lifetime value, not just first revenue.
- 13:06 The warehouse streams continuously; you can hammer it with queries without hitting API rate limits.
- 14:26 Ad-platform APIs are write-only for the agent (upload creative, turn ads off, move ads). All reads come from the warehouse.
- 15:09 "Grokbot got my Facebook Ads account banned" stories are agents breaking API terms with thousands of requests per second (the "drunk uncle" analogy, 15:09-15:47).
- 18:52 A Google Ads agent audits live search terms for buyer intent vs the landing page before spend; 5,000 terms in 20 seconds. (Vendor claim, no numbers on results.)
- 21:27 Algorithms now match good creative to the right audience, so the bottleneck is creative volume and quality; Greg adds the missing piece: a "swipe warehouse" of thousands of examples.
- 31:22 ChatGPT Image 2.5 is "the best that we've seen" for static ads; models are swappable through a unified API (Kie "Kai AI" (ASR?)).
- 33:33-34:50 Cost trick: generate Seedance at 480p, then upscale and add blur with FFmpeg. 1080p native "costs I think $14".
- 34:50-35:43 Word-by-word transcript is matched to the script; mispronounced words (example "Calendly") are found by timestamp and patched.
- 36:59 A real creator source image, remixed (background, age, ethnicity), avoids the "plasticky" Seedance look.
- 39:01-39:38 One UGC ad cost about $4.75 projected; motion graphics add cents; about $5 each; target about $3; 100 ads about $500 vs $500+ for one ad previously.
- 40:21-41:27 Agents can run a human UGC creator network through the Tribe or Side Shift APIs, about $40 per video plus a spend-based bonus; the agent sends the script and brief.
- 44:46 "You don't need God in a box to run a Facebook ads account"; build the top 1% media buyer's job as code with a thinking loop and a live data stream.
- 45:16-45:48 Quality gate pattern: generate, vision model checks against rules, send back, repeat; typically 2-3 loops. Used for regulated (financial) clients.
- 46:26 AI avatar ads sometimes beat human creators with the same script; "I don't know why. It just hits."
- 47:30-48:00 Creative velocity: move clients from 10 ads/month to cohorts of 30; Meta (Andromeda) concentrates spend on ads that find converters (example: 2 demos at $50 vs $150 average, then spend stops on that ad).
- 48:32 Each generation prompt is a JSON blob; store it and join to ad performance for "cellular level" attribution at 1,000-ad scale.
- 49:10 "This is where every company is going to be in five years."

## Concepts & definitions
- Marketing engineer: person who builds the agent environment and skills instead of doing the production (00:26-00:43, 08:35).
- Environment / petri dish: data + tools + platform access given to the agent (07:25).
- Data pipeline vs data warehouse: Airbyte moves data from sources; ClickHouse stores it; the agent queries only the warehouse (09:51-13:06).
- Write-only platform token: Facebook "marketing API" token used only for uploads and edits, never reads (14:26).
- Skill (as used here): a slash command (`/static-ads`, `/ugc`) that does real multi-step work: research, generation, edit, upload. Not text templating (24:44).
- Graft CLI: package carrying the platform knowledge ("marketing engineering cloud") that the skills call (23:21).
- Swipe warehouse: thousands of example ads, not a small swipe file (21:27-22:07; tools: sublime.app, Cosmos at 50:23).
- Jobs to be done, not employees: model each human task as code, not as a persona (44:13).
- Creative velocity: ship many variants; the ad platform picks winners (47:30).
- Quality gate / recursive loop: vision model approves or sends back (45:16).
- Walled garden for video generation: send exact script, exact voice MP3 and a reference image together so Seedance cannot invent (32:06-33:33).
- Cloud-hosted harness: run Claude Code in the cloud to produce 100 creatives in parallel (35:43-36:18).

## Evidence & examples cited
- Live demo, 23:21-30:37: `/static-ads <brand URL>` run on Idea Browser, Late Checkout, Aime Leon Dore, Cursor, David (protein bar), Robinhood, Teenage Engineering suggested. Cursor had zero Facebook ads in the library (27:38). Idea Browser concepts: "Stop guessing which idea to build", "Build what people already search for", "Your ChatGPT ideas are generic", "Don't waste 6 months on a dud", "1,948 ideas worth building" (26:53). No performance results shown.
- UGC demo, 29:49-39:01: `/ugc` wrote a script from the concepts, used a pre-built avatar, rendered about 5 minutes; Greg: "she looks insanely real" (38:14). Cost about $4.75.
- Admitted flaw: motion graphics "didn't do this perfect on the first shot"; frame-by-frame check "we probably need to build into this" (42:47).
- Google Ads agent: live search term audit (18:52). Shown only as a story, code "here" but not displayed.
- Claims without data: avatar beats human (46:26); "95% is good out the other side" (46:26); cohorts of 30 yielding 2 demos at $50 (47:30); viral creator "Hector" doing the per-video UGC model (40:53, not verified).
- Not shown: any Facebook upload, any live ad spend, any ROI figure.

## Resources mentioned (every tool, model, app, skill, prompt pattern)
Agents / harnesses: Claude Code; "Grokbot" (Grok Bot, per transcript); "a Dots (ASR?)" harness at 05:46; "doesn't matter what harness" (01:49).
Data: Airbyte (pipeline, open source); ClickHouse (warehouse, sponsor-style shout-out, "awesome partner" 11:06); sources named: Facebook Ads, Google Analytics, HubSpot, "post-dog" (PostHog?), payment processor.
Ad platforms: Facebook/Meta marketing API token, Google Ads API, Meta Andromeda (47:30); Facebook Ads Library scraped per brand (24:01).
Platform: Graft (graft.com, CLI, multiplayer team sharing, free to start, raising seed 51:16); a Notion doc with API-token setup steps (15:47, "I'll send this to you", not linked in transcript).
Generation models: ChatGPT Image 2.5 (statics; also "image two" per Greg 30:37); Seedance (video; "Seed Dance"); Nano Banana (swap-in option); voice clone via "foul" / Fal (ASR?) for audio MP3; Fal for transcription (17:28).
Tool APIs: "Kai AI" (Kie.ai? ASR?) unified API subscription; Fal; OpenRouter (LLMs); Apollo; GetLeads ("get leads", email and person data; "great partner" 17:28).
Video editing: FFmpeg (upscale and blur 34:11); word-level transcription matching; "Tesseract from Raj" for captions and motion graphics (37:33; also "Mirage Tesseract" 05:46; exact name uncertain).
Creator networks: Tribe, Side Shift (about $40/video).
Swipe tools: sublime.app, Cosmos (50:23). Review analogy: CodeRabbit / "Reptile" (Greptile?) code-review style eval (43:25).
Skills: `/static-ads`, `/ugc`, a Google Ads agent skill, brand style guide as markdown skill file (29:11). Skills are "in the description" (not in the transcript).
Prompt patterns: brand URL to style guide + ad library + Reddit/social pain points + 5 concepts + generate; script + voice MP3 + reference image sent together; vision-model gate loop; JSON generation-spec stored per ad; creative-director agent fed Ogilvy books and 100 top creative podcasts (49:42).

## Notable quotes
- 05:11 "All marketing is now just code. It's just software and tokens."
- 08:35 (Greg) Your job is "the machine around all these models, agents, ... context, ... evals."
- 08:35 "Get out of the way of the agents. You are actually in the way. Your job is to be a conductor."
- 15:09-15:47 "You should assume your agents are like drunk patrons at a restaurant." / "your drunk uncle at the local Irish pub."
- 44:13 "You don't need God in a box to run a Facebook ads account. It's actually a terrible way."
- 44:46 "What's the top 1% media buyer doing? How do I turn that into code with a thinking loop, with a live data stream?"
- 46:26 "$300 to have the UGC creator, a motion graphics person ... or I can go and pay $4. And 95% is good."
- 47:30 "You're just feeding the beast. It is smarter than you."
- 49:10 "You will not be able to win unless you do this."

## Open questions / follow-ups
- Skill files are only in the YouTube description; not captured. Fetch and read them before copying any step (do not rely on this summary for prompts).
- No evidence any of these ads converted. Ask: CPA, CTR, spend per winner, and what "95% is good" means.
- Fit to our plan: this covers paid statics and UGC avatar video. Nothing on build-in-public vertical video, AEO content, or warm/cold email. Cold email is promised for a later episode (50:50); consider searching for that episode.
- Is the Airbyte + ClickHouse stack overkill at agency-startup size? A smaller store (Postgres/SQLite or PostHog) may do; decide after we have more than one data source.
- Avatar-ad disclosure and platform policy (AI UGC labelling, FTC endorsement rules) is not discussed.
- Brand-style and trademark: demo ran on third-party brands (Cursor, Robinhood) without permission; do not copy for client work.
- Cost: verify Seedance 480p+upscale price, ChatGPT Image 2.5 price, and the billing lane against our subscription-first rule (Kie.ai and Fal are on the metered OK list; confirm).
- Resolve ASR names: Kie.ai vs "Kai AI", Fal vs "foul", Tesseract/Mirage, PostHog, Greptile, "Dots".
- Audit the "write-only token, reads from warehouse" rule for our own accounts, and the Meta Andromeda claim.

## Workflow, step by step
This is the system as shown, rebuilt from the transcript. Items marked [gap] were described but not shown.

Roles (one agent harness, job-based, not personas, 44:13):
1. Research agent (brand extractor).
2. Concept/copy agent (pain points, outcomes, 5 concepts).
3. Static creative agent (image model).
4. UGC script writer.
5. Voice agent (voice-clone read).
6. Video agent (Seedance, with reference image).
7. Editor agent (FFmpeg, transcript fixer, captions/motion graphics).
8. QA/creative-director gate [gap: planned, not built].
9. Media-buyer agent (uploads, turns off ads) [gap: described, upload not shown].
10. Optional: creator-manager agent via Tribe/Side Shift API.

Infrastructure (run once):
1. Pipeline: Airbyte syncs Facebook Ads, Google Analytics, HubSpot, PostHog(?), payment processor into ClickHouse continuously (09:51-13:06).
2. Agent gets read access to ClickHouse only.
3. Create Facebook Ads marketing API token and a Google Ads API token; use for writes only (14:26). Setup steps are in a Notion doc [gap: not linked].
4. Provide tool keys: Kie.ai/"Kai AI" unified image+video API, Fal (transcription and voice), OpenRouter (LLM), Apollo/GetLeads (lead data) (16:51-17:28).
5. Install skills via the Graft CLI or paste skill files into Claude Code (22:07, 23:21). Graft is optional; the open-source way is the pieces above.
6. Add a brand style guide markdown file per brand (29:11) and a swipe warehouse of example ads (sublime.app/Cosmos) (50:23).

Skill A: `/static-ads <brand URL>` (24:01):
1. Scrape the site for colors, fonts, style guide.
2. Pull the brand's Facebook Ads Library (if any).
3. Research pain points and desired outcomes from Reddit and other social conversations.
4. Propose 5 static concepts with headlines.
5. Generate images with ChatGPT Image 2.5 (swap to Nano Banana by changing the endpoint) (31:22).
6. Output: ad images. Next: upload via the Facebook API to a new ad set (29:49).
7. Review gate: human looks at output [implied]. Regulated clients get the vision-model loop (45:16).

Skill B: `/ugc` (29:49-39:01):
1. Write a script from the concepts.
2. Voice-clone read to MP3 (Fal).
3. Send script + MP3 + remixed real-creator reference image to Seedance together at 480p (32:06-33:33); optional product-in-hand reference.
4. Transcribe the output word by word; compare to the script; patch mispronounced words by timestamp (34:50-35:43).
5. Upscale and add blur with FFmpeg (34:11).
6. Add captions and motion graphics with Tesseract using the word-level transcript (37:33). Vision check frame by frame [gap, 42:47].
7. Output: finished ad (~$4.75, about 5 min render). Review gate: 8/10 or 9/10 score before a human sees it (Greg's proposal, 43:25; Schneider agrees, will add) [gap].

Optional human-creator branch: send script/brief to Tribe or Side Shift API, pay about $40/video plus bonus, then add motion graphics to the creator video (40:21-41:27).

Data loop (47:30-48:32):
1. Ship cohorts of about 30 creatives; platform picks winners.
2. Store every generation prompt as a JSON blob in the database; join to ad id and warehouse data; report which creative traits win; feed back into the next cohort.
3. Retire ads the platform stops spending on.

Schedules: none stated. The warehouse sync is continuous (13:06); a cloud-hosted harness can run 100 creatives in parallel (35:43). Cohort size depends on ad budget and CPL "formula" (not given).

Outputs: static ad images, finished UGC videos, uploaded ad sets, a per-ad JSON log.
Review gates: human taste before go-live (02:56); planned vision-model score gate (43:25); recursive vision loop for regulated copy (45:16).
Not in this episode: Google Ads agent code, cold-email/TAM/waterfall enrichment, SEO (50:50).
