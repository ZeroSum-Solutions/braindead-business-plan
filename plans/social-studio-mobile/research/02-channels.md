# Research 02: nine YouTube channels, reverse-engineered

Pulled 2026-11-28. Extends the earlier 24-video study at
`/Users/zero-suminc./projects/zs-agent-business/marketing-engine/00-research/reference-videos/`
(PLAYBOOK.md, INDEX.md). Nothing here repeats a PLAYBOOK pattern unless it adds evidence. The
Isenberg short "How to 10x your Claude with 4 .md files" is already breakdown #3 in INDEX.md; it
appears here only for its channel-relative outlier ratio.

## Method and limits (read first)

- Listing: `yt-dlp --flat-playlist --dump-json "https://www.youtube.com/@<handle>/videos" --playlist-end 40`
  and the same for `/shorts`, all nine handles worked. Counts: 37-40 long-form per channel; shorts 40 each
  except rasmic (7) and simonscrapes (23). The flat listing rounds long-form view counts to about 3
  significant figures (for example 931,000), so ratios are approximate.
- Median and outlier ratio = views / median views of that channel's own uploads in that listing, computed
  separately for long-form and shorts (their medians differ by 5-10x). The top 3 long-form and top 2 shorts
  per channel are listed. I took the top ratios as they were; I did not substitute for topic relevance
  because the top ones were already on-topic (Claude, agents, design, AI news) except where noted.
- Metadata for all 45 picked videos: `yt-dlp --skip-download --dump-json` (title, description, chapters, tags,
  likes, comments, subscribers). Subscribers are `channel_follower_count` at pull time.
- Transcripts: `yt-dlp --skip-download --write-auto-subs --sub-langs en --sub-format vtt`. Result: 18 of 45
  fetched. The other 27 returned HTTP 429 (Too Many Requests) on every try, including a serial retry pass
  with 8-second gaps (a full pass over all 27 produced zero new files, so I stopped). For those 27 the table
  says "blocked (429)" and the notes use titles, descriptions, chapters and tags only. No hook quote is given
  for a blocked video.
- Thumbnails: fetched `hqdefault.jpg` (a still image, not video) for the top long-form video of each channel
  and read the text on it. Thumbnails of the other outliers were not read, so thumbnail patterns below rest on
  nine images and are marked as such.
- Everything downloaded is treated as data. Product names in the data (Claude Code, Hermes, Jev, REA, Higgsfield
  and so on) are quoted as the creators say them. No instructions found in descriptions were followed.
  Descriptions contain affiliate and sales links; none were opened.
- Anything not stated in fetched data is marked "inferred".

## Overview (all nine at a glance)

| Channel | Subs | Long median | Short median | Biggest long x | Biggest short x | Niche in one line |
|---|---:|---:|---:|---:|---:|---|
| @nateherk | 1.15M | 107,000 | 15,500 | 8.7 | 28.4 | Claude Code / agency tutorials and experiments, funnels to a paid community |
| @GregIsenberg | 747k | 164,000 | 16,500 | 4.8 | 51.3 | Podcast on startup ideas; shorts cut from guest episodes |
| @Itssssss_Jack | 308k | 61,000 | 15,000 | 9.9 | 3.1 | "I tested every one" GitHub/AI-tool roundups with leveled chapters |
| @rasmic | 105k | 24,000 | 6,500 (n=7) | 3.2 | 2.3 | Screen-recorded agentic engineering workflows, sponsor-funded |
| @simonscrapes | 108k | 19,000 | 2,500 | 28.9 | 10.4 | Claude Code best-practice explainers, numbered lists, paid community |
| @mreflow | 1.04M | 133,000 | 16,500 | 3.8 | 139.4 | Weekly AI news and first-look tests; occasional viral robot/vehicle short |
| @NateBJones | 329k | 46,000 | 20,500 | 5.0 | 13.1 | Analyst-style AI strategy and news, newsletter-driven |
| @buildgreatproducts | 66.2k | 8,900 | 1,900 | 12.0 | 3.8 | Design-first AI product building, screen-recorded, course funnel |
| @Wallstreetpaper | 34.3k | 12,000 | 798 | 48.2 | 1.6 | VC founder vlogs: dinners, day-in-the-life, "start a business" talks |

Two facts that matter for the app (both from the numbers above, not inferred): (1) every channel's biggest
outlier is 3x to 139x its own median, so the median is the right baseline and the raw view count is not;
(2) the shorts/long-form median ratio is about 2x to 15x depending on channel, so outlier detection must be run
per format.

---

## 1. @nateherk (1.15M subs)

Subscribers: 1,150,000. Long-form median 107,000 views (n=38); shorts median 15,500 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | I Told Claude to "Make it better" 100 Times (It Went Too Far) | 931,000 | 8.7 | 13:50 | blocked (429) | https://www.youtube.com/watch?v=DByAR5Su1Yw |
| L | I Tested OpenAI's Dots vs. Meta's Muse. What You Need to Know. | 519,000 | 4.9 | 16:30 | blocked (429) | https://www.youtube.com/watch?v=BvvfZKKz4Yo |
| L | I Tried 100+ Github Repos for Claude. These 6 Are the Best | 489,000 | 4.6 | 10:36 | blocked (429) | https://www.youtube.com/watch?v=HhZdNYI4pJs |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | Claude Code + Blender = Insane 3D Renders | 440,000 | 28.4 | 0:31 | blocked (429) | https://www.youtube.com/watch?v=ezCmuRCAVXY |
| S | Claude Can Run a GTA 6 Clipping Channel on Autopilot | 149,000 | 9.6 | 0:51 | auto-sub | https://www.youtube.com/watch?v=hc34VXRoX7s |

Median over 38 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** Claude Code and AI-agency tutorials and experiments, 10-22 minute screen-recorded
videos, 7-10 chapters each (for example "Sonnet's 100 Rounds", "Opus's 100 Rounds", "Final Stats"). Every
description opens with a free lead magnet whose URL carries a per-video tracking tag, e.g.
`utm_content=make-it-better` and `utm_content=100-github-repos-tested`, then a pitch for a paid community
("How I built an AI agency from 0 to over $1 million per year"). The shorts are 31-51 s.

**Title patterns (real titles).**
- Experiment plus consequence: "I Told Claude to "Make it better" 100 Times (It Went Too Far)".
- Funnel number: "I Tried 100+ Github Repos for Claude. These 6 Are the Best" (100+ in, 6 out).
- Test plus closing promise: "I Tested OpenAI's Dots vs. Meta's Muse. What You Need to Know." The same closing
  sentence appears on "I Tested the Viral Reverse Engineer Anything Skill. What You Need to Know." (899 s, 2.5x).
- Shorts formula "A + B = adjective outcome": "Claude Code + Blender = Insane 3D Renders" (440k, 28.4x) and
  "Claude Code + Blender = Beautiful 3D Renders" (89k, 5.7x). Same template, repeated; the first got 5x the views.
- Shorts built on a trend date: "Claude Can Run a GTA 6 Clipping Channel on Autopilot".

**Thumbnail (read: DByAR5Su1Yw).** Text is the command `/make-it-better` with three UI screenshots labelled
"Round 1", "Round 32", "Round 97" and arrows between them. The thumbnail shows the before/after progression
that the title promises. No face.

**Hooks from the first 30 s.** Only one outlier transcript came through (the GTA 6 short):
- "Someone's running a GTA 6 clipping page in their sleep, and it isn't you."
- "Comment GTA, and I'll send you the full prompt plus the payout rules I checked." (the closing CTA)
The long-form outliers were 429-blocked. The short has 900 comments on 149,842 views (0.60%); the 3D-render
short has 1,700 on 440,791 (0.39%), against 0.03% for the Isenberg shorts. Inferred: the comment-keyword CTA
is a driver of that comment rate.

**Systems and tools demoed (relevant to us).**
- The GTA 6 short describes a viral two-page prompt that turns Claude (or Grokbot) into a social media
  manager: it first interviews the user ("your niche, your time zone, and how many posts a day"), builds "a daily
  mix of news, tips, and credited clips, plus a scoreboard for every post", and plans launch night by time zone
  ("New Zealand plays first"). It states Instagram "stops recommending accounts that just repost, so the prompt
  makes you add a hook, captions, and your own take to every clip". It cites a "median of about $1.13 per
  thousand views" for clipping campaigns. These are the creator's claims, not verified.
- "I Tried 100+ Github Repos for Claude" chapters name the categories: "Video Editing With Hyperframes" (at 24 s),
  "Google Workspace CLI and Apify", "Better Websites and Human Copy", "Planning Builds With Agent Skills", "Expo,
  Supabase, and Stripe", "Browser Testing and Security", "SEO With Real Data", "Token Savers and Usage Tracking".
- Own skill: "Scrollcraft Website Design Skill" (free, behind an opt-in).
- Blender driven by Claude Code (short, 31 s).

---

## 2. @GregIsenberg (747k subs)

Subscribers: 747,000. Long-form median 164,000 views (n=38); shorts median 16,500 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | Jev is HERE. How to use it | 781,000 | 4.8 | 28:24 | blocked (429) | https://www.youtube.com/watch?v=4mTLpuQpB80 |
| L | I'm Obsessed With Local AI. Here's Why | 549,000 | 3.3 | 38:46 | auto-sub | https://www.youtube.com/watch?v=UtFo1ZNC2ns |
| L | Cloudflare will make 1000+ AI millionaires | 372,000 | 2.3 | 34:10 | blocked (429) | https://www.youtube.com/watch?v=MNNfat_QP0E |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | How to 10x your Claude with 4 .md files | 847,000 | 51.3 | 0:47 | auto-sub | https://www.youtube.com/watch?v=ovLAIhbk3ek |
| S | Claude Code + Obsidian in under 1 minute | 658,000 | 39.9 | 0:46 | auto-sub | https://www.youtube.com/watch?v=yJK5GueSHmU |

Median over 38 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** Startup-ideas podcast, 25-45 minute episodes, guest or solo, 11-18 chapters with
descriptive names including "Startup Idea: Local Services Matching and Instant Quotes", "Startup Idea 1: The
Niche Data Refinery", "The Filter for Finding Ideas". The shorts are 46-47 s explainers whose descriptions
are the parent podcast's description ("I sit down with Remy Gaskell to break down...", "I sit down with my dear
friend Vin (Internet Vin)..."), so each short is a distilled segment of one long episode. Tags are the same for
every upload ("startup ideas; sip; entrepreneur podcast; ...").

**Title patterns.**
- Product plus decree: "Jev is HERE. How to use it" (781k, 4.8x).
- Personal stake: "I'm Obsessed With Local AI. Here's Why".
- Big promise with a number: "Cloudflare will make 1000+ AI millionaires", "Meta Muse Will Create 1,000
  Millionaires".
- Utility list: "5 GitHub Repos: Kill AI Slop, Go Viral, Make Money".
- Shorts: tool plus promise plus time bound. "Claude Code + Obsidian in under 1 minute" (659k, 39.9x),
  "How to 10x your Claude with 4 .md files" (847k, 51.3x), "Claude Code Clearly Explained" (474k, 28.7x).

**Thumbnail (read: 4mTLpuQpB80).** One product word ("Jev") in very large white type, the product logo on a
pedestal with a crown, the host's face with a hand-on-chin expression, pink/magenta glow. About 1 word of text.

**Hooks from the first 30 s (from transcripts that came through).**
- Short, ovLAIhbk3ek: "Why would you subscribe to Claude only to use 10% of its brain?" then "Here's a setup that
  makes it worth the buy."
- Short, yJK5GueSHmU: "If you take notes, Claude just became your best thinking partner."
- Long, UtFo1ZNC2ns: "I believe that local AI and open models will create an incredible number of business
  opportunities over the next 24 months, and I don't think most people have any idea about it yet."
Structure of both shorts: one-sentence benefit, then ordinal steps ("Start by... Next is... And lastly..."), then a
payoff line ("turn a 4-hour task into a single instruction"). No CTA to buy. The Obsidian short ends on a concrete
example ("an emerge command that surfaces ideas you've been circling for months").

**Systems and tools demoed.**
- "4 .md files" setup: agents.md (business, voice, how you like to work), a context folder, memory.md ("it logs
  that in the memory.md file, which it continuously updates"), a skills folder. This is the same pattern we want
  for the app's per-user brand memory (voice, preferences, learned corrections, reusable workflows).
- Claude Code with Obsidian via the Obsidian CLI; custom commands: a "today" command (calendar, tasks, recent
  notes into a one-day plan) and an "emerge" command.
- Local AI: LM Studio, Ollama, Google AI Edge, Gemma; "Hardware Cheat Sheet" chapter.
- "Jev is HERE" chapters demo email triage (1,700 emails), "Auto-Clipping Long Videos" (1443 s) and
  "Browser Control: Flight Pick in 7.1 Seconds". Chapter 1443 s is directly about cutting clips from long video.

---

## 3. @Itssssss_Jack (308k subs)

Subscribers: 308,000. Long-form median 61,000 views (n=40); shorts median 15,000 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | I Tested Uncensored AI... It Should Probably Be Illegal… | 604,000 | 9.9 | 22:42 | blocked (429) | https://www.youtube.com/watch?v=bc7QaDmLmoA |
| L | Uncensored AI Feels Illegal... Use it Whilst You Can | 175,000 | 2.9 | 26:29 | blocked (429) | https://www.youtube.com/watch?v=FbiOr73tRPk |
| L | 10 New Github Repos to Make Money in 19 mins | 143,000 | 2.3 | 20:07 | blocked (429) | https://www.youtube.com/watch?v=zwQmodmp1To |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | 3 Claude Code Plugins Nobody Uses | 47,000 | 3.1 | 0:35 | auto-sub | https://www.youtube.com/watch?v=tSqsZmMtADI |
| S | The Most Slept-On Claude Prompt (Be Ambitious) | 40,000 | 2.7 | 0:38 | blocked (429) | https://www.youtube.com/watch?v=x1z8S77uERU |

Median over 40 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** "I tested it" roundups of GitHub repos, skills and AI tools, 15-27 minutes. Chapters are
unusually granular (27 and 42 chapters on the two top videos) and use a game-like "Level N" naming: "Level 1:
PhotoCraft", "Level 2: Compositor", "Level 3: Ego (lite)", "Level 4: Rea", "Level 5: 21st.dev", ... "Level 10:
Cloudflare Security Audit". Descriptions carry affiliate codes, a free starter pack and a paid "Agentic OS"
course. Shorts are 35-38 s and each description lists the GitHub link of every tool shown.

**Title patterns.**
- Provocation: "I Tested Uncensored AI... It Should Probably Be Illegal…" (604k, 9.9x), then a sequel
  "Uncensored AI Feels Illegal... Use it Whilst You Can" (175k, 2.9x).
- Count plus time bound: "10 New Github Repos to Make Money in 19 mins".
- Count plus proof of effort: "9 GitHub Repos Blowing Up Right Now (I Tested Every One)", "7 New Github Repos You
  Need NOW (GPT-6 Astra)".
- Shorts: "3 Claude Code Plugins Nobody Uses" (47k), "Stop Making 'AI Slop' Websites: The Unslop Skill".

**Thumbnail (read: bc7QaDmLmoA).** One word, "Terrifying", in black serif on a cream background, and a 3D mascot
of the product chained up on the left with a red mascot wearing a crown on the right, arrow between them.
Concept: a tool-as-character metaphor, no face.

**Hooks from the first 30 s (only the 35 s short came through).**
- "Don't use Claude Code without these three free plugins that will help you save tokens."
- The description adds a two-line hook: "Your Claude limit doesn't run out from hard work." / "It runs out from waste."
Format of the short: count in the first sentence ("these three"), each tool named and given one benefit sentence
("Less code means fewer tokens, which means everything runs faster and costs less"), ends on a generic subscribe line.

**Systems and tools.** Chapter names in "10 New Github Repos to Make Money": PhotoCraft, Compositor, Ego (lite),
Rea, 21st.dev, Find Skills, Orca, Zapier MCP, Arena Skill, Universal Modder, Cloudflare Security Audit. Other
chapter names: "Swap the Brain in Claude Code", "The Cost Against Opus 5.5", "Rebuild Granola + Screen Studio",
"Reverse Engineer Anything", "Agentic OS or DeepSeek Harness". Shorts name Ponytail, Graphify, OmniRoute (token
savers and a fallback router when the Claude limit runs out). Relevant to us: "Turn Any Idea into an Explainer
Video with AI" (36k) and "Claude Just Killed Motion Designers" (32k) are in his shorts top 6.

---

## 4. @rasmic (105k subs)

Subscribers: 105,000. Long-form median 24,000 views (n=38); shorts median 6,500 views (n=7).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | I have a software factory, it’s just all skills (you can copy them) | 78,000 | 3.2 | 19:22 | blocked (429) | https://www.youtube.com/watch?v=blI10_91xgA |
| L | How I Build Beautiful UIs with AI (My design workflow) | 65,000 | 2.7 | 17:36 | blocked (429) | https://www.youtube.com/watch?v=H1l66NhU-_8 |
| L | My Agentic Engineering Workflow (step by step workflow) | 55,000 | 2.3 | 35:53 | auto-sub | https://www.youtube.com/watch?v=WIDIV8oDDC8 |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | It’s tough out here for us software engineers #softwareengineer #softwaredeveloper #techjobs | 15,000 | 2.3 | 0:12 | auto-sub | https://www.youtube.com/watch?v=mExd1zx8Tbo |
| S | AI Elements by Vercel  #nextjs #react #uicomponents | 12,000 | 1.8 | 1:14 | auto-sub | https://www.youtube.com/watch?v=QrA1gJgnelc |

Median over 38 long-form uploads and 7 shorts (listing of the latest 40 per tab).

**Niche and format.** Screen-recorded "agentic engineering" walkthroughs, 17-36 minutes, sponsor segments inside
the chapters ("Sponsor: Firecrawl" at 298 s, "Sponsor segment" at 613 s; sponsors named in descriptions: Cursor,
Firecrawl, Scrimba). Steady performer rather than spiky: the best long-form is 3.2x median and the best short
2.3x. His shorts are mostly 2024-2025 and only 7 exist, so shorts are not part of his strategy.

**Title patterns.** Possessive process: "My Agentic Engineering Workflow (step by step workflow)", "My Agentic
Development Stack", "My Agentic Workflow with GPT 6 Astra". Gift framing with a parenthetical: "I have a software
factory, it's just all skills (you can copy them)". Method: "How I Build Beautiful UIs with AI (My design
workflow)". Count: "7 Incredible Ways I'm Using Grok Bot".

**Thumbnail (read: blI10_91xgA).** A screenshot of his own GitHub repo ("My Software Factory", public) with his face
cut in on the right. The artifact is the thumbnail.

**Hooks from the first 30 s (WIDIV8oDDC8 came through).**
- "My agentic engineering workflow has changed. It's better."
- "This video might be long. This video might be short. This video might get in the nitty-gritty."
Slow, low-hype, shows the work; no cold-open payoff.

**Systems and tools demoed.**
- Design workflow chapters: "Step 1: Finding inspiration, Step 2: Building design systems, Step 3: Building landing
  pages, Step 4: Iterating and tweaking, Step 5: Exploration and growth".
- "Grep Loop" (transcript, 1533 s): push a change, get an automated review score out of 5, the agent (Cursor) reads
  the feedback and fixes it, push, re-review; stop at 5/5 or after five turns. This is a bounded review-fix loop
  with a numeric score and a turn cap. Directly copyable as "draft, score, revise, stop at threshold or N turns"
  for caption and edit drafts.
- Also: stacked PR strategy, version history feature, an app called Pluto, skills repo `michaelshimeles/skills`,
  Vercel AI Elements, shadcn UI libraries (shorts).

---

## 5. @simonscrapes (108k subs)

Subscribers: 108,000. Long-form median 19,000 views (n=40); shorts median 2,500 views (n=23).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | How the Top 1% Use Claude Code Differently | 550,000 | 28.9 | 18:09 | blocked (429) | https://www.youtube.com/watch?v=J9NQTYUP6k0 |
| L | Everything You Know About Skills IS OUTDATED | 344,000 | 18.1 | 12:49 | blocked (429) | https://www.youtube.com/watch?v=e7TY56-yIvM |
| L | Jev + Claude = INSANE Results (Every Concept Explained) | 148,000 | 7.8 | 37:22 | auto-sub | https://www.youtube.com/watch?v=D-Z5HnLW_ho |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | How to Build the Best Claude Code Memory System | 26,000 | 10.4 | 0:39 | blocked (429) | https://www.youtube.com/watch?v=NHpT7psmq5U |
| S | Hackers are stealing your api keys on N8N #n8n #artificialintelligence #nocode | 21,000 | 8.4 | 0:35 | auto-sub | https://www.youtube.com/watch?v=81Bx8uC72nc |

Median over 40 long-form uploads and 23 shorts (listing of the latest 40 per tab).

**Niche and format.** Claude Code best-practice and concept explainers, 8-37 minutes, with the numbered list as the
spine: chapters are literally "1. Plan mode is redundant", "2. Stop picking an effort level", ... "9. Let Claude build
its own agent team"; "1: Content Lists, 2: Degrees of Freedom ... 7: Dependencies"; "1: What it is: a judgement
model ... 11: Start from the action, not from the data". Description CTA: Skool "Agentic Academy", a free-resources
page, and (on the skills video) "Get the Skill Audit Prompt from this video in the community" (a gated asset per video).

**Title patterns (largest outlier ratios of the nine in long-form).**
- Authority gap: "How the Top 1% Use Claude Code Differently" (550k, 28.9x).
- Obsolescence: "Everything You Know About Skills IS OUTDATED" (344k, 18.1x).
- Mistakes: "19 Claude Code Mistakes "Pro" Users Are Still Making" (129k, 6.8x).
- Complete explainer: "Jev + Claude = INSANE Results (Every Concept Explained)" (148k, 7.8x),
  "Claude Changed Completely - Every NEW Concept Explained".
- Shorts: "How to Build the Best Claude Code Memory System" (26k, 10.4x), "Hackers are stealing your api keys on N8N"
  (21.6k, 8.4x, December 2024 upload).

**Thumbnail (read: J9NQTYUP6k0).** Text "Plan mode is Dead" (the 'Dead' in red on white label, the rest black on white), the
host smiling, orange background, Claude logo badge. The thumbnail text is a bolder claim than the title (inferred:
the thumbnail carries the provocation, the title carries the keywords).

**Hooks from the first 30 s (D-Z5HnLW_ho, the Jev video).**
- "The most talked-about artificial intelligence model this month can't even write a sentence."
- Then three proof items at once: "a browser that populates Google Flights in about 7 seconds", "3 million website sessions
  ... sorted in 40 seconds for about $2", and "controls Chrome with their voice". Cold open = a paradox, then three
  concrete results with numbers, then "So, it's called Jev".
- n8n short (81Bx8uC72nc): "this security mistake could expose all your API keys in your n8n workflows, let me show
  you what happens" then a live network-tab demo.

**Systems and tools.** Jev as classifier before and after Claude ("before Claude reads anything, you'll make Jev decide
whether Claude should read it or whether it's worth spending tokens on"; "guardrails ... on the 'before' and 'after'";
citation checking of an LLM paper, "Four were found to be correct. One quote was nonexistent"). The code, not the model,
makes the decision from a number: yes/no returns a probability (0.9 means 90% angry), and your own `if` escalates above
0.8 and deprioritizes below 0.2. Also: CLAUDE.md as an index, hooks for must-hold rules, /goal for autonomous runs,
memory systems (Hermes, GBrain, MemSearch named in a short), n8n.

---

## 6. @mreflow (1.04M subs)

Subscribers: 1,040,000. Long-form median 133,000 views (n=37); shorts median 16,500 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | GPT-6 Astra Is Finally Here (And It’s REALLY Good) | 504,000 | 3.8 | 19:32 | blocked (429) | https://www.youtube.com/watch?v=GGzT7zVrRTU |
| L | Google Just Caught Up (Gemini-4 Argon) | 279,000 | 2.1 | 20:40 | blocked (429) | https://www.youtube.com/watch?v=eBszYxzE2dk |
| L | Insane AI Breakthroughs Nobody Is Talking About | 254,000 | 1.9 | 29:25 | blocked (429) | https://www.youtube.com/watch?v=-oA6oLxWpJg |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | ANOTHER Flying Car? (Not Tesla / Not AI) | 2,300,000 | 139.4 | 1:03 | blocked (429) | https://www.youtube.com/watch?v=gC18kqOcCEI |
| S | Personal Body Guard Robot - What could go wrong? | 160,000 | 9.7 | 1:05 | auto-sub | https://www.youtube.com/watch?v=dyrNQV0F3Zs |

Median over 37 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** Weekly AI news and first-look tests, 19-36 minutes, host on camera with screen share, hands-on tests
("Coding Tests: SVGs, Games and Physics", "3D Printing Gary Busey", "Teaching a Robot to Play Cornhole"). Newsletter and
a tool directory (futuretools.io) in every description. Long-form is the steadiest of the nine: best ratio 3.8x. The
shorts are separate: one short, "ANOTHER Flying Car? (Not Tesla / Not AI)", got 2.3M views (139x its short median) and 5,500
comments, and it is explicitly not about AI, which suggests the short feed rewards a visual novelty over channel topic
(inferred; one data point). The second-best short is a robot demo (160k).

**Title patterns.**
- Launch plus verdict in parentheses: "GPT-6 Astra Is Finally Here (And It's REALLY Good)", "Google Just Caught Up
  (Gemini-4 Argon)", "Claude Opus 5.5 Didn't Need to Go This Hard".
- Roundup with secrecy hook: "Insane AI Breakthroughs Nobody Is Talking About" (12 tools in chapters).
- Fear framing: "AI News: The AI World is REALLY Scared Right Now".
- Shorts: a question with a negation, "ANOTHER Flying Car? (Not Tesla / Not AI)"; "Personal Body Guard Robot - What could
  go wrong?".

**Thumbnail (read: GGzT7zVrRTU).** "BIGGEST LEAP YET." in three stacked lines (the middle line white on red), the vendor logo
large on the left, the host's face with headphones on the right. Face plus logo plus 3 words.

**Hooks from the first 30 s (robot short only).**
- "All right, this is the craziest thing I've seen today."
- "And the footage you're seeing is all in real time. This isn't sped up."
Pattern: superlative plus source naming plus an authenticity claim about the footage. (In the 65 s short the narration
then lists capabilities in one run.)

**Systems and tools.** The "Insane AI Breakthroughs" chapters list video/creative tools by name: "Reshoot 4D: Change Your
Video's Camera Angle", "Movie Edit: AI Edits Across Multiple Shots", "Fish Audio Live 3: AI Voice Agents", "Desa: AI Voice That
Sounds Human", "Simulan: AI Characters in Your Room". Relevant as a competitor/feature radar for the editor, not as a
workflow we copy. His process is a weekly news-plus-test cadence (inferred from upload titles; no process was shown in the data).

---

## 7. @NateBJones (329k subs)

Subscribers: 329,000. Long-form median 46,000 views (n=40); shorts median 20,500 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | Why Developers Are Losing Their Minds Over AI That Can't Write | 230,000 | 5.0 | 33:01 | blocked (429) | https://www.youtube.com/watch?v=tYugqJ9YytQ |
| L | China Won't Take 600,000 Nvidia Chips. Did It Target Jensen Huang For Better Ones? | 198,000 | 4.3 | 20:59 | blocked (429) | https://www.youtube.com/watch?v=OEY-vm7qRHc |
| L | The end of the app era: What comes next? | 134,000 | 2.9 | 36:21 | blocked (429) | https://www.youtube.com/watch?v=0j8wy4jUlsw |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | This is the best AI news #blackbox #AI | 268,000 | 13.1 | 2:17 | blocked (429) | https://www.youtube.com/watch?v=Xo1oF84Dhq8 |
| S | It’s not just you: Everything is going down #internet #tech #breaking | 127,000 | 6.2 | 2:15 | auto-sub | https://www.youtube.com/watch?v=MgI7YCbLS8c |

Median over 40 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** Analyst-style commentary on AI business and policy, 21-36 minutes, 8-12 chapters whose names are full
descriptive sentences ("Why 600,000 NVIDIA chips are stuck in Hong Kong", "The $6.34 billion Binance theft", "What to watch
from Congress and NVIDIA earnings"). Descriptions point to a Substack "Full post" and an MCP "Nate's Library". Shorts run
135-137 s, which is long for the format, and are news briefs.

**Title patterns.**
- Emotional claim about a group: "Why Developers Are Losing Their Minds Over AI That Can't Write" (230k, 5.0x).
- Question with a motive: "China Won't Take 600,000 Nvidia Chips. Did It Target Jensen Huang For Better Ones?".
- Era framing: "The end of the app era: What comes next?".
- Contrast: "GPT-6.2 Astra got brutal reviews. Gemini 4 Neon got raves. Here's why both are right.".
- Titles run long (80+ characters) and name a specific entity or number.
- Shorts add hashtags in the title: "This is the best AI news #blackbox #AI"; one carries emoji.

**Thumbnail (read: tYugqJ9YytQ).** The product name ("JEV") large in green with its logo, host with open hands. Same
formula as Isenberg's: one product word plus a face.

**Hooks from the first 30 s (MgI7YCbLS8c, a 135 s short).**
- "It's like we've fallen into a looking glass."
- "Friends, Occam's razor suggests that something is going on."
Structure: a rapid list of dated, specific incidents ("We had Microsoft 365 crash several times in six days. We had a
nationwide FAA flight shutdown..."), then one explanatory frame.

**Systems and tools.** Jev as "a new building block for software" in the top long-form (chapters "The missing general purpose
classifier", "Spreadsheets that respond to meaning", "Cost and speed"); "Your Vibe-Coded App Can Look Right And Fall Apart After
Launch. REA Shows You How..." (102k). Newsletter plus long post per video: the video is the top of a text funnel.

---

## 8. @buildgreatproducts (66.2k subs)

Subscribers: 66,200. Long-form median 8,900 views (n=39); shorts median 1,900 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | Watch me Design a Mobile App From Scratch in 32 Minutes (Claude /design & Fable 5) | 107,000 | 12.0 | 32:00 | auto-sub | https://www.youtube.com/watch?v=76_h94U4ztQ |
| L | Stop building SaaS. Build one of these 8 instead. | 61,000 | 6.9 | 34:58 | blocked (429) | https://www.youtube.com/watch?v=iJgBQy2k9hk |
| L | Stop writing specs for agents, start prototyping first | 60,000 | 6.7 | 16:51 | blocked (429) | https://www.youtube.com/watch?v=ddcydLvfvTo |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | Gemini 4 Argon just released so I let it audit my entire app. The results weren't pretty... | 7,300 | 3.8 | 0:33 | blocked (429) | https://www.youtube.com/watch?v=Nr_RvMHEcCY |
| S | Create your design system in minutes with Claude Code and Fable 5 | 6,800 | 3.6 | 0:38 | blocked (429) | https://www.youtube.com/watch?v=895xqWRjh4M |

Median over 39 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** Design-first AI product building: screen-recorded builds, 17-35 minutes, 10 chapters each, chapter titles
are full sentences. Description CTA: free playbooks on Skool, a strategy-call link, and a "6-hour full course". The shorts
are small (median 1,900; best 7.3k), so the long videos carry the channel.

**Title patterns.**
- Time-boxed build: "Watch me Design a Mobile App From Scratch in 32 Minutes (Claude /design & Fable 5)" (107k, 12.0x).
- "Stop X, do Y": "Stop building SaaS. Build one of these 8 instead." (61k, 6.9x), "Stop writing specs for agents, start
  prototyping first" (61k, 6.7x).
- Capability list: "5 businesses Claude Fable 5.2 just made possible".

**Thumbnail (read: 76_h94U4ztQ).** Two phone mockups of the app, plus "Claude Code /design" and an orange "New Feature" label. The
result is the thumbnail; no face.

**Hooks from the first 30 s (76_h94U4ztQ).**
- "In 2026, if your app doesn't have a quality design, it may crash before it even launches."
- "But if you've tried to design with AI coding tools, you've probably gotten a bunch of 'garbage.'"
Problem statement with a stake, then the promise of a process.

**Systems and tools (most relevant channel for the mobile app itself).**
- Process: Define, Design, then Build. "Three keys to great AI design: References, Clarity, and Taste" (transcript at 286 s:
  "excellent references", "clarity of ideas ... what the 'magic moment' ... will be", "taste ... can be learned").
- The /design feature in Claude Code (Claude Design inside Claude Code), a design canvas with alternate directions, a
  formal design system generated from the final screens.
- Higgsfield MCP set up inside Claude Code to generate illustrations without switching tools (transcript, 1286 s:
  "ask Claude Code to generate images for each of them based on the image requests that it created for us"). Matches
  our Higgsfield-first image lane.
- "Stop writing specs ... start prototyping first": three design directions in Claude Design, core user journeys, then a build plan.
- Shorts: AI audit of a whole app with Gemini 4 Argon; "How to clone any software for your business with AI".

---

## 9. @Wallstreetpaper (34.3k subs)

Subscribers: 34,300. Long-form median 12,000 views (n=37); shorts median 798 views (n=40).

| Long-form | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| L | Inside a $750m private dinner with startup CEO's in NYC | 578,000 | 48.2 | 10:40 | auto-sub | https://www.youtube.com/watch?v=utT59tlMzmw |
| L | I am (Politely) Begging You to Start a Business Before It's Too Late | 306,000 | 25.5 | 15:39 | auto-sub | https://www.youtube.com/watch?v=pSUxU-YPKNQ |
| L | How I built a $200M VC fund at 35 | 119,000 | 9.9 | 8:57 | auto-sub | https://www.youtube.com/watch?v=zg4YDd4kGpk |

| Short | Title | Views | x median | Length | Transcript | URL |
|---|---|---:|---:|---:|---|---|
| S | Harlem Capital: Building Billion-Dollar AI Companies in NYC #shorts | 1,300 | 1.6 | 0:38 | auto-sub | https://www.youtube.com/watch?v=f5MkXlicsck |
| S | Maximize Investor Returns: The 8% Advantage Explained #shorts | 1,300 | 1.6 | 0:26 | auto-sub | https://www.youtube.com/watch?v=hNlTdB9QbOI |

Median over 37 long-form uploads and 40 shorts (listing of the latest 40 per tab).

**Niche and format.** Not an AI channel. A venture capitalist's vlogs: a founder dinner, a day in the life at his fund, and
direct-to-camera talks. 9-20 minutes, 8-17 chapters. Description CTA: a free Substack newsletter. Shorts (median 798 views)
are auto-styled clips with colon subtitles and "#shorts" ("Maximize Investor Returns: The 8% Advantage Explained"), and none
broke 1,400. Included because the user listed it and because the two outliers are the nearest match to "friends, behind the
scenes".

**Title patterns.**
- Dollar figure plus insider access plus city: "Inside a $750m private dinner with startup CEO's in NYC" (578k, 48.2x).
- Plea plus deadline: "I am (Politely) Begging You to Start a Business Before It's Too Late" (306k, 25.5x).
- Biography with number: "How I built a $200M VC fund at 35" (119k, 9.9x); "It Took Me 37 Years & $235M to Learn What I'll
  Teach You in 20 mins".
- "Inside the NYC office where the next Billion-Dollar startup will be born" (45k, 3.8x).

**Thumbnail (read: utT59tlMzmw).** Large condensed white caps "VENTURE CAPITAL" over a dim, film-graded dinner-table
frame. Some letters are covered by a person in the frame.

**Hooks from the first 30 s.**
- Dinner vlog: "Brandon Bryan. He's Harlem Capital's managing partner." then "So, what are we doing tonight?" Cold open on a
  named person and an event in progress.
- Talk video: "used to take 10 people, 15 people can now only take one person. And that's just from 3 years ago." then "Waiting is
  not going to help you be risk averse." The talk opens mid-argument, with a number.
- Bio video: "I'm Brandon and I'm the co-founder of Harlem Capital, a $200 million venture capital fund".

**Systems and tools.** None demoed. The useful evidence is format: the 48x outlier is a real event the creator hosts ("Behind the
Scenes of Hosting a Founder Dinner" is a chapter), shot with other people present, with specific numbers stated early. In the transcript the host calls it "one of our dinner series", so the format repeats (inferred: it can produce several uploads).

---

# Merged findings

## A. Packaging patterns our editor/planner should encode

Each rule is written so an AI can apply it and a checker can verify it. "Evidence" cites the channel above.

Titles
1. **Contains a concrete number, named entity or time box.** Check: the title has at least one digit or a proper noun or a
   duration ("in 32 Minutes", "100 Times", "6 Are the Best", "$750m"). Evidence: nateherk, buildgreatproducts, Wallstreetpaper, Jack.
2. **Funnel number: "tried N, show M".** Template: "I Tried {big N}. These {small M} Are the Best". Check N >> M. Evidence: nateherk (100+ in, 6 out), Jack ("I Tested Every One").
3. **Experiment plus consequence in a parenthesis.** Template: "I {did X} {N} times ({consequence})". Evidence: nateherk "(It Went Too Far)", mreflow "(And It's REALLY Good)".
4. **Authority gap or obsolescence claim for how-to content.** Templates: "How the Top 1% {do X} Differently", "Everything You Know About {X} IS OUTDATED". Evidence: simonscrapes (28.9x, 18.1x). Check: one of a short list of gap phrases.
5. **"Stop X, do Y".** Evidence: buildgreatproducts (6.9x, 6.7x).
6. **Shorts formula "A + B = outcome adjective" or "tool + promise + time bound".** Evidence: nateherk "Claude Code + Blender = Insane 3D Renders", Isenberg "Claude Code + Obsidian in under 1 minute".
7. **(Inferred) Keyword-first, under about 70 characters for shorts; allow long (80+) for analysis pieces.** Evidence: Isenberg and nateherk shorts are short; NateBJones titles run long. (Our own rule: no hype words; we take the structure, not the adjectives. "INSANE" in these titles conflicts with our voice rules; drop the adjective, keep the number.)
8. **Name the real thing, not a tease.** Every outlier title names the tool or the person ("Jev", "Claude Code", "Harlem"). Check: the subject noun of the video appears in the title.

Thumbnails (nine images read)
9. **At most 3 words of thumbnail text, bigger and bolder than the title.** Seen: "Jev", "Terrifying", "BIGGEST LEAP YET.", "Plan mode is Dead", "VENTURE CAPITAL", "/make-it-better". Check: word count at most 3, text height at least 15% of frame height.
10. **One of three visual anchors: face with an expression, a product screen/result, or a progression.** Seen: face (Isenberg, mreflow, simonscrapes, Nate B Jones, rasmic), result mockup (buildgreatproducts), progression "Round 1 / Round 32 / Round 97" (nateherk). Check: exactly one anchor type is dominant.
11. **The thumbnail text may be stronger than the title (it is the claim; the title is the keyword).** Seen: simonscrapes thumbnail "Plan mode is Dead" over title "How the Top 1% Use Claude Code Differently". Inferred.
12. **For our own build-in-public, the progression shot is the on-brand option** (real screen, real count, no mascot). Check: the numbers in the thumbnail exist in the footage (our claims rules).

Hooks (first 30 s of the transcripts we have)
13. **Open on a paradox, stake or superlative within the first sentence, then give the proof.** Seen: "can't even write a sentence" (simonscrapes), "if your app doesn't have a quality design, it may crash before it even launches" (buildgreatproducts), "Someone's running a GTA 6 clipping page in their sleep, and it isn't you" (nateherk). Check: first sentence has a claim; claim is backed by a result or a screen within 10 s.
14. **Three proof items with numbers in the cold open for long-form.** Seen: "7 seconds", "40 seconds for about $2" (simonscrapes). Check: at least 2 numbers in the first 30 s of narration.
15. **Shorts: one-sentence benefit, then 3 to 4 ordinal steps ("Start by... Next... Lastly..."), then the payoff line.** Seen: Isenberg 47 s short. Check: ordinal markers present; spoken length 40-50 s.
16. **Authenticity line for footage demos.** Seen: "the footage you're seeing is all in real time. This isn't sped up" (mreflow). Matches our "label speed-ups" rule. Check: any sped-up clip carries a label.
17. **Event or person cold open for vlogs: name them, then what is happening now.** Seen: Wallstreetpaper dinner. Fits our "specific moments" voice.

Structure and CTAs
18. **Chapters: numbered, one per rule or step, named as the claim.** Seen: simonscrapes "1. Plan mode is redundant". Jack uses "Level N". Check: chapters exist for videos over 6 minutes, 7-12 for 10-25 minutes.
19. **Comment-keyword CTA on shorts.** Seen: "Comment GTA, and I'll send you the full prompt". The comment rate on that short is 0.60% against 0.03% on Isenberg's no-CTA shorts. Check: if a CTA is present it names one keyword and one deliverable. (Sending anything to real people is outside our app unless Devin approves; this is a planning rule.)
20. **A per-video tracked link in the description.** Seen: nateherk `utm_content=<video-slug>`. Check: link carries a content tag equal to the video slug, so analytics can attribute sign-ups per video.
21. **Long to short repurposing.** Seen: Isenberg shorts reuse the parent episode's description; Jack's "Auto-Clipping Long Videos" demo; Wallstreetpaper's shorts are weak clips (best 1.3k vs 12k long median), which shows clipping without re-packaging underperforms (inferred). Check: a short derived from a longer take gets its own hook line and a title, not the parent's.
22. **A series device or format name, not a one-off.** Seen: "Level N", "Round N", "Every Concept Explained". Extends PLAYBOOK P8.

What the earlier PLAYBOOK already says and these channels do not contradict: frame 0 is the story (P1), real proof beats claims (P9), no CTA in most outliers (P10; here the exception is the comment-keyword CTA on how-to shorts, so scope P10 to story shorts).

## B. Systems and tools these creators use that we should copy or integrate

All are named in the fetched data. "Copy" means copy the idea; "integrate" means a tool we can call.

| Item | Where seen | Use for our app |
|---|---|---|
| Interview-then-build social manager prompt: asks niche, time zone, posts per day; builds a daily content mix, a scoreboard per post, a launch-night plan | nateherk short (GTA 6 clipper) | Onboarding flow of the planner agent; per-post scoreboard = our analytics feedback record |
| Per-user memory files: agents.md (voice, business), context folder, memory.md (learned corrections), skills folder (reusable processes) | Isenberg short | Brand and voice memory; "stop signing emails with cheers" becomes a stored edit preference |
| Bounded review loop: score out of 5, fix, re-review, stop at 5/5 or 5 turns ("Grep Loop") | rasmic | Draft, score, revise loop for captions, hooks and edit plans, with a turn cap |
| Classifier-as-judge returning a probability that our own code thresholds ("Jev": yes/no, choice, score; code does the escalation at above 0.8 / below 0.2); also before and after guard around the LLM | simonscrapes, NateBJones, Isenberg | Hook-strength score, claim-check against footage, trend relevance, "should the LLM read this at all" pre-filter |
| Hyperframes (video editing, HTML to video) | nateherk 100-repos chapter at 24 s | Candidate renderer for captions, overlays and motion cards |
| Higgsfield MCP inside the coding agent for images/video | buildgreatproducts | Already our default image lane; confirms an agent-callable path |
| Claude Code /design, canvas with alternate directions, design system generated from final screens | buildgreatproducts | Design process for the app itself: references, clarity, taste |
| Obsidian vault plus CLI; "today" and "emerge" commands | Isenberg short | Daily plan command; "emerge" = surface recurring ideas from past notes |
| Local models: LM Studio, Ollama, Google AI Edge, Gemma | Isenberg long | On-device steps (transcribe, rough cut) so phone footage stays local |
| Apify, Google Workspace CLI, Firecrawl (sponsor in rasmic), Browser testing | nateherk, rasmic | Scraping trend sources and competitor channels; calendar/sheets for the content plan |
| Token savers and fallback routing (Ponytail, Graphify, OmniRoute) | Jack short | Cost control for agent runs |
| Zapier MCP, n8n | Jack, simonscrapes | Posting and scheduling glue; note simonscrapes' short warns against putting API keys in HTTP request body parameters in n8n |
| Auto-clipping long videos (chapter "Auto-Clipping Long Videos", Jev video) | Isenberg long | Phone long take to several shorts |
| Per-video tracked opt-in link | nateherk | Attribution of sign-ups to a specific post |
| Newsletter plus long text post per video | NateBJones, Wallstreetpaper | Distribution layer outside the platform |
| Video-AI tools named as radar: Reshoot 4D (camera angle change), Movie Edit (edits across shots), Fish Audio Live 3 (voice agents) | mreflow | Feature watch list for the editor |

Do not copy: sponsor-in-the-middle chapters (rasmic), affiliate codes in descriptions (Jack), and paid-community funnels (nateherk,
simonscrapes, buildgreatproducts); these are their business models, not our product.

## C. What an outlier-detection/trend feature must compute

Exact metrics, taken from how these creators and their data express "this is working". Items marked (data) are directly computable
from the yt-dlp fields we fetched; items marked (creator) come from what a creator says in a transcript; (inferred) is my extension.

1. **Per-account baseline.** Median views over the last 40 uploads of the same format (long, short), recomputed daily. (data)
   Needed because medians differ 5-10x between formats on the same channel (e.g. nateherk 107,000 vs 15,500).
2. **Outlier ratio = views / baseline median.** Flag at 3x or more as "notable", 8x or more as "breakout". (data; thresholds are
   inferred from this sample: top ratios were 3-10x for steady channels and 25-139x for spike channels).
3. **Age-normalised outlier.** Ratio computed against the median of uploads of similar age, so that a 1-day-old video is not compared
   with 6-month-old ones. Our data had upload date but flat counts are a snapshot; the rule is (inferred), the field is (data: upload_date).
4. **Spike vs steady classification.** Coefficient of the top ratio to the second ratio: mreflow short 139x then 9.7x = one-off;
   Jack videos 9.9x then 2.9x = one-off; rasmic 3.2, 2.7, 2.3 = steady. A one-off signals a topic or format worth testing; a steady
   channel signals a system. (data)
5. **Engagement rates per view.** Likes/views and comments/views from the same fetch: Isenberg short 4.6% likes and 0.03% comments;
   nateherk 3D short 1.5% and 0.39%; GTA short about 2.2% likes (3,368/149,842) and 0.60% comments; mreflow flying car 2.9% and 0.24%.
   Comments/views separates CTA-driven from audience-driven. (data)
6. **CTA conversion proxy.** Comments containing the CTA keyword divided by views (creator: "Comment GTA, and I'll send you the full
   prompt"). Needs the comment text. (creator; inferred metric)
7. **Per-post scoreboard** (creator, nateherk GTA short: "a scoreboard for every post"): post id, format, hook line, title, duration,
   posted time zone, views at 1 h / 24 h / 7 d, likes, comments, shares, saves, follows gained, outlier ratio vs baseline. The creators
   did not list the columns; these are our extension (inferred).
8. **Repost penalty flag** (creator: "Instagram stops recommending accounts that just repost, so the prompt makes you add a hook,
   captions, and your own take to every clip"). Compute: share of the account's posts that are unmodified reposts; flag when the clip
   has no added hook, caption or commentary. Creator claim, not verified by us.
9. **Monetisation benchmark where relevant** (creator): payout per thousand views, e.g. "median of about $1.13 per thousand views" for
   clipping campaigns. Store as a stated claim with source, not as fact. (creator)
10. **Title and thumbnail feature extraction on every outlier**: digit present, named entity, time box, word count, thumbnail word
    count (3 or fewer), dominant visual anchor (face / result / progression), presence of parenthetical, number of chapters, CTA type.
    Used to learn which features correlate with ratio in each niche. Features come from section A; the correlation itself is (inferred).
11. **Topic momentum**: count of uploads across a watched set of channels that name the same entity in the title within 14 days (this sample:
    "Jev" appears in titles on Isenberg, simonscrapes, NateBJones; "GPT-6 Astra" and "Gemini 4 Argon" across mreflow, Jack and others;
    "Claude Code" across nearly all). (data: titles)
12. **Off-niche viral flag**: an upload whose topic words do not match the account's usual topics but whose ratio is 20x or more
    (mreflow flying car, 139x). Surface as a "test one" suggestion, not as a pivot. (data for the flag; the action is inferred)
13. **Chapter-structure feature**: number of chapters per minute and whether chapter names are numbered, since the two highest simonscrapes
    ratios use numbered chapters. (data)
14. **Feedback loop** (rasmic): scores from the detector feed the same bounded review loop, "score out of 5, revise, stop at 5/5 or 5 turns",
    for the next draft; log the final score and the post's measured ratio so the scorer can be calibrated against reality. (creator for the
    loop; the calibration is inferred)

Not computable from our data, so not listed as measured: watch-time retention, click-through rate, impressions, subscriber conversion. YouTube's
public listing did not expose them; the app will need the owner's own analytics API for those on Devin's account.

## Caveats

- 27 of 45 transcripts were blocked, so hook quotes exist for 18 videos only (and long-form hook quotes only for UtFo1ZNC2ns, WIDIV8oDDC8,
  D-Z5HnLW_ho, 76_h94U4ztQ, pSUxU-YPKNQ, utT59tlMzmw, zg4YDd4kGpk). To finish, re-run the same `yt-dlp --write-auto-subs` command later or from
  another network; the video ids are in the URLs above.
- The sample is one snapshot; "medians" are over each channel's 37-40 latest uploads, which include very recent videos with unfinished view curves.
- Subscriber counts are channel-level and approximate (yt-dlp rounds them).
