# Research 01: six reference videos for the mobile AI social studio

Date: 2026-11-28. Scope: what each video teaches about workflow, tools, agent architecture, editing technique and features to build.

## How this was sourced (read first)

- Metadata (title, channel, length, date, views, chapters, description) came from `yt-dlp --dump-json` / `--print`. Views are as of 2026-11-28.
- YouTube returned HTTP 429 on caption downloads for 5 of 6 videos (`yt-dlp --write-auto-subs --sub-langs en --skip-download`, retried with 45 s waits across 4 passes). Only video 4 (9XvKyoz6Nmo) returned native auto-captions.
- Fallback for the other videos: download the original English audio and run local `whisper-cli` (model `ggml-base.en.bin`, `-mc 0`). The first audio pull picked an auto-dubbed track (Bengali) and produced garbage; it was discarded and redone with a `format_note!*=dubbed-auto` filter. Whisper `base.en` is a small model: expect mishearings. Known ones: "Hicksfield/Hicksville" = Higgsfield, "Rockbot/Grockbot" = Grok Bot, "Jeff" = Jev, "Matic" = Mautic, "Chatwood" = Chatwoot, "Cell Bird" = Sellbird, "hosting your" = Hostinger, "Cloud Design" = Claude Design, "Cloud Code" = Claude Code. I normalised these names in the report from the video descriptions/chapters; I did not change the raw transcripts.
- Transcripts are in `/Users/zero-suminc./projects/zs-agent-business/plans/social-studio-mobile/research/transcripts/<videoId>.txt`. Timestamps are `[m:ss]`. Video 2 has only the first 90 s (Whisper). Video 4 is YouTube auto-captions.
- Everything downloaded was treated as untrusted data. No instructions inside transcripts or descriptions were followed. Video 3's description and speech mention API keys and a sponsor code; none were used.
- Items marked **(inferred)** are my reading, not something the video states. Everything else is from the transcript, metadata or frames.
- Product claims in the videos (revenue, saves, savings) are the speakers' own claims and are unverified.

---

## Video 1: "Claude + Carousel Maxxing. Only 2% Post Like This on Instagram."

- ID: QSNU1_71nLo. Channel: Grow with Alex. Length 11:35. Uploaded 2026-11-25. Views 12,442.
- URL: https://www.youtube.com/watch?v=QSNU1_71nLo
- Transcript: Whisper (captions 429). Sponsor: Higgsfield (disclosed at 2:48 and 10:50).

### Summary

1. The creator says he analysed 900 carousels, only 2% "blew up", and they share five traits: cover, swipe, visuals, system, reach (0:00-0:21). He claims 300k+ saves in 2026 (0:06, description).
2. He rejects likes as the metric. The metrics that matter are sends (shares), saves and swipe depth, because Instagram can re-show a carousel starting at slide 2 if someone scrolls past (0:33-1:06). His example post: about 1,400 likes, 2,700 saves, 1,300 shares, 800 comments, 72% non-follower reach (1:10-1:20).
3. He turns the craft into a 35-point checklist across five parts (7 checks for the cover, 7 for the swipe, 7 for visuals, 7 for system, 7 for reach). The checklist is the product spine of his paid "Carousel Engine" (8:06-8:46).
4. He uses Claude as a judge. He gives Claude his flopped carousel and asks it to judge the cover "the way a scrolling brain does": does anything break the pattern, where does the eye land, can you say what it is about in 6 words, is there a reason to swipe. Claude scored it 3/10 (2:24-2:44).
5. He then has Claude "swipe through" every slide and give a per-slide verdict: reason to swipe or reason to leave. Verdict: slide 3 repeats the cover list, 5 slides use an identical template, 10 slides could have been 7 (4:29-4:49).
6. Image workflow runs inside Claude through Higgsfield's MCP (10:54-10:57): (a) six alternative backgrounds for one cover with same face, text and crop, then Claude picks which stops the scroll on a phone (2:48-3:06); (b) one panorama picture stretched across 5 slides, cut at each edge so the slides line up when swiping (4:51-5:10); (c) Claude browses Pinterest in Chrome for real reference photos, Higgsfield makes clean studio versions and removes the background (6:21-6:36); (d) Topaz text-upscale mode on Higgsfield to fix soft text after Instagram compression, with a warning that it misspelled his name so text must be checked (6:39-6:52).
7. System: write words first (hook, payoff, proof, ask), keep an ideas list, batch 3-4 carousels in one sitting, make the template once and swap words and pictures, keep a swipe file, learn from the best post, and post on a schedule you can keep (7:12-7:56).
8. Reach: make it worth saving and worth sending, ask for one thing, treat the first caption line as a second hook, reply to comments in the first hour, post when followers are active (Instagram Insights), bring back winners with a new cover (8:47-9:37).
9. Closing exercise: he remade the flop in three styles and asks viewers to vote, and says the fix was "saying the thing more clearly", not better pictures (9:59-10:22). Adoption advice: pick the 2-3 checks you skip most each week rather than all 35 (10:24-10:46).

### Tools and techniques named

| Tool or technique | What it does | Timestamp |
|---|---|---|
| Claude (as scroll-brain judge) | Scores a cover on pattern break, eye landing, 6-word clarity, reason to swipe; gave 3/10 | 2:24-2:44 |
| Claude (slide-by-slide swipe test) | Per-slide "reason to swipe or leave" verdict; found 3 wasted slides | 4:29-4:49 |
| Higgsfield via MCP inside Claude | Backgrounds, panorama, object cutouts, upscale, all driven from the chat | 2:48-3:06, 10:54-10:57 |
| 6-background test | Same face/text/crop, only scene changes; Claude picks the winner for phone view | 2:57-3:06 |
| Panorama split across 5 slides | One continuous image cut so slides align, making the swipe the point | 4:51-5:10 |
| Pinterest in Chrome (agent browsing) | Claude finds real premium reference photos before generation | 6:23-6:28 |
| Background removal / studio cutouts | Clean object cutouts that drop into slides | 6:28-6:36 |
| Topaz text upscale on Higgsfield | Sharpens soft text after Instagram compression; needs proofreading | 6:39-6:52 |
| Instagram Insights "most active times" | Choose post time just before followers' peak | 9:26-9:33 |
| 35-point checklist + "scroll test prompt" | The rubric the judge runs (free vault link in description) | 9:55-9:57, description |
| "Carousel Engine" | His paid system: idea in, hook + slides + visual out, in your brand; 4 weeks of carousels in under an hour | 8:06-8:40 |

### Ideas to build into our app

1. **Scroll-brain preflight score before posting.** A Claude/Jev judge scores the cover and each slide or first 3 seconds on pattern break, eye landing, 6-word clarity, reason to continue; output a score plus fixes. (2:24-2:44)
2. **Per-slide / per-beat retention critique.** Run the same judge across every slide of a carousel and every beat of a video, flag repeated templates and redundant beats (10 to 7). (4:29-4:49)
3. **Checklist as a living rubric in the app.** Store the checks as rows, let the user pick 2-3 focus checks per week, and have the preflight grade only those plus a hard core. (10:24-10:46)
4. **Cover/thumbnail variant generator with an AI winner.** Generate N backgrounds or styles for one cover with fixed face/text/crop, then rank for phone-size legibility. (2:48-3:06)
5. **Metrics that match the platform's real signals.** Dashboard leads with shares/sends, saves, swipe-through depth and non-follower reach, not likes. (0:33-1:20)
6. **Panorama carousel.** One image split across slides with aligned edges. (4:51-5:10)
7. **Reference-first asset making.** Agent finds real reference photos, then makes clean studio cutouts, rather than generating from nothing. (6:21-6:36)
8. **Text-fidelity check.** After any upscale or generation, OCR the text and diff it against the intended copy; the video shows the upscaler misspelled a name. (6:46-6:52)
9. **Batch plan + ideas list + swipe file.** An ideas backlog, a "swipe file" saved from other creators' posts, batch-create 3-4 pieces, and a template locked once. (7:22-7:43)
10. **Winner recycling.** Detect the best post and propose a new cover/angle to repost. (9:33-9:37, 7:45-7:49)
11. **First-line caption hook and single-CTA enforcement.** Linter for caption line 1 and "one ask only". (9:08-9:20)
12. **Post-time picker from the account's own Insights.** (9:26-9:33)

---

## Video 2: "He Saw 100 One-Person AI Startups in China. Here's What's Coming | Piyush Shah" (INTRO ONLY, as a style reference)

- ID: RZC4x6g7Zsk. Channel: Learn By Doing Podcast (on-screen brand: Masters' Union University). Length 1:12:03. Uploaded 2026-11-17. Views 81,570.
- URL: https://www.youtube.com/watch?v=RZC4x6g7Zsk
- Method: downloaded first 90 s at 640x360 (`yt-dlp --download-sections "*0-90"`), 23.976 fps. ffmpeg scene detection (`gt(scene,0.25)`) gave about 60 trigger points in 90 s, but many are animated caption pops inside one shot, so I counted shots from contact sheets at 2 s steps plus 17 larger frames. Whisper transcribed the intro audio. I did not analyse the other 70 minutes.
- Content of the video is a podcast interview about AI startups and shopping; the content itself is not relevant to our app. Only the editing is.

### Shot-by-shot, 0:00-1:30

The first ~66 s is a **cold-open "highlight reel"** of the strongest sound bites, then a disclaimer card, then the real interview starts. (inferred: this reel is a retention device placed before the long interview.)

| Time | What is on screen | Editing / motion note |
|---|---|---|
| 0:00-0:05 | Guest on dark studio background, phrase "USA is INVENTING AI" | Caption built from a flag-filled "USA" block and white label bars; word "AI" slams in on a white bar. Brand logo bug top right all the way through |
| 0:05-0:07 | ChatGPT/OpenAI logo on a white card, then a CNBC article screenshot with the headline highlighted yellow ("Nvidia's investments grow to $99 billion...") | B-roll insert with a highlighter-style marker on the key phrase. Evidence cutaway while the guest says "pumping money, trillions" |
| 0:07-0:11 | Factory shot of a car assembly line ("China is industrializing AI"), then guest with "It's embedding AI" and "on every goddamn thing you can think of" | Captions appear in white rounded boxes with small green corner handles (looks like a design-tool selection box), key word in a box, filler words in plain small text above/below |
| 0:11-0:14 | Guest with a grey duplicated portrait of him ghosted at right; "Democratizing AI" caption | Cut to a punch-in framing, ghost echo adds depth |
| 0:14-0:22 | "How do I use AI to solve for" then split-screen of surgeons (HEALTH) and a trading screen (FINANCE) then "MASSES" in huge type over the guest | Word-by-word reveal; stock B-roll in split panels as the sentence lists categories; MASSES blown up to fill a third of the frame |
| 0:22-0:28 | UPI logo over a rotating Earth, guest, "that 100 other countries" | Logo-over-globe graphic as a visual metaphor for "went global" |
| 0:28-0:30 | A hand-in-pixel "Search" button with cursor (retro UI) | 1-2 s metaphor cutaway: "Internet came" |
| 0:30-0:32 | Phone in hand scrolling short video | "Social came, social commerce happened" cutaway |
| 0:32-0:41 | Wide two-shot of host and guest in yellow chairs on a warm stage, captions "Then if AI is gonna be such a big thing / that we all will consume"; then a tight guest shot "Why shouldn't Shopping & Commerce change in this AI world" | Alternates wide (for context) and tight (for emphasis); captions sit near the speaker, key noun gets the white box |
| 0:41-0:46 | Guest on dark background with a quote card: "Let's be one of the first / few people to disrupt shopping in this AI first world" | Quote typed in line by line, with the open-quote mark; it is quoting a third party, so the caption style switches to a plain white text on dark (no box) to signal "quote" |
| 0:46-0:48 | "This is gonna be the ChatGPT moment" with box on "ChatGPT moment" | Highest-emotion line, boxed |
| 0:48-0:55 | Host question: "You've mentored and backed..." with "Mentored and backed" then "Ikigai" in a large box over the host | Host cut-in for the question-style hook; word "Ikigai" boxed |
| 0:55-1:05 | Guest: "how anyone can build a meaningful business without being super deep [on AI]"; then a small humanoid robot walking on a stair B-roll; "Why are you guys thinking" with "thinking" boxed | Mix of caption box, small text fillers, and one 2 s B-roll |
| 1:05-1:10 | Marketing person B-roll with caption "I'm just / Marketing person", then a blurred, zoomed guest with Hindi caption "kisne socha yeh?" | Quick comedic stock B-roll; code-switched caption |
| 1:08-1:15 | "DISCLAIMER" title card on black, multi-colour gradient title, 4 short paragraphs of fine print, held about 5 s | Hard cut from reel to black card = end of cold open |
| 1:15-1:30 | Host seated, then two-shot, lower third "KAMAYANI SADHWANI, HEAD OF UG VERTICAL & PG PROGRAM, MASTERS' UNION UNIVERSITY"; host reads welcome from a card ("Very warm welcome, Piyush") | Clean standard interview open: lower third appears about 1:20 (frames show it at 1:24), flat lighting, no more motion graphics |

Whisper intro transcript (raw, for the audio structure): 0:00 "U.S. is inventing AI, frontier models, pumping money, trillions of dollars." 0:05 "China is industrializing AI." 0:07 "It's embedding AI on every goddamn thing you can think of." 0:11 "India can do a great job of democratizing AI." 0:14 "How do I use AI to solve for health or financial services for 500 million people, masses at scale?" ... 0:45 "...let's be one of the first few people to disrupt shopping in this AI first world." 0:47 "This is going to be the ChatGPT moment of shopping." (Whisper wrote "chat jiggity"; context makes it ChatGPT.)

### Style takeaways measured from the reel

- **Cut rhythm:** about 25-30 distinct shot changes in about 66 s, so a new visual every 2-3 s; B-roll inserts last 1-3 s. (my count from the 2 s contact sheets; approximate.)
- **Caption system:** a single repeating template: white rounded rectangle with green corner handles around the one key word, smaller unboxed words around it for the rest of the phrase. The box appears word-by-word in sync with speech. Large single-word treatments ("MASSES", "AI", "Ikigai") for peak words. Quotes switch to plain white text on dark.
- **Layout under captions:** guest framed left or right, caption on the opposite side; wide shots only when the host is involved.
- **Evidence cutaways:** screenshot with a yellow highlighter pass (CNBC), logos on clean cards (OpenAI, UPI), stock for categories (health/finance split panels).
- **Palette:** near-black warm studio, white caption boxes, one accent (green handles), small brand bug top right throughout.
- **Structure:** hook reel (about 66 s) -> disclaimer card -> normal interview. The reel contains thesis lines in the order a story would: problem, competitor comparison, opportunity, "ChatGPT moment" payoff, then the open question ("how do you figure out...").

### Ideas to build into our app

1. **"Hook reel" auto-assembler:** from a long recording, pick the 6-10 best 3-7 s sound bites, order them as thesis, contrast, opportunity, payoff, and cut them as a cold open before the main video. (0:00-1:05)
2. **Key-word box captions:** word-timed captions where the agent picks the one key word per phrase and draws the selection-handle box; plain text for the rest; bigger scale for peak words; a different style for quotes. (0:00-1:05)
3. **Auto B-roll metaphor cutaways:** when the speaker names a thing (a company, "search", "social", "factory", "health/finance"), insert a 1-3 s matching logo card, screenshot with highlighter, or stock clip. (0:05-0:30)
4. **Highlighter-on-screenshot evidence shot:** capture a web article, mark the cited phrase in yellow. (0:05)
5. **Split-panel list reveals** for "X, Y, Z" lists. (0:14-0:22)
6. **Wide/tight alternation rule** for two-person shots driven by who is talking and emotional emphasis. (0:32-0:48)
7. **Lower third and disclaimer card templates** per brand. (1:08-1:24)
8. **Brand bug and warm-dark colour grade as a preset.** (whole reel)

---

## Video 3: "you need to try Nod RIGHT NOW!! (n8n's open-source AI agent)"

- ID: _rUMZwo_bY0. Channel: NetworkChuck. Length 17:00. Uploaded 2026-11-28. Views 118,346.
- URL: https://www.youtube.com/watch?v=_rUMZwo_bY0
- Transcript: Whisper (captions 429). Sponsor: Hostinger (disclosed 0:57-1:42). Chapters from the description.

### Summary

1. Nod is an open-source, self-hosted personal AI agent from n8n Labs. It is positioned against hosted personal agents Dots, Grok Bot and Claude Duet; the host's pitch is that you choose the model (cloud or local), it runs on your own hardware, and its security defaults are strong (0:00-0:26, description).
2. Install: a one-click app on a Hostinger KVM4 VPS in about 2 minutes (0:44-1:55). First-run setup connects email through Composio, then a model provider (ChatGPT subscription login, any API key, or a local/own server; a "Hostinger AI router" provider was just added) (1:55-2:57).
3. Product surface: one continuous chat (no new chats), scheduled tasks, app connections plus custom MCP, Telegram and WhatsApp access, desktop app, and an "automatic preparation" setting that does proactive work (3:08-3:38).
4. **The Vault**: a password and credit-card store for the agent. The agent never sees secrets (3:39-5:41). Architecture: Pi (an open-source harness) is the harness inside Nod; the agent runs in its own container; web visits happen in a separate container running Vercel Labs' Agent Browser, which hands the agent text only (4:43-5:08). When a password field is reached the agent is told to stop, and server code matches the domain and fills it in, "blindfolding" the agent (5:08-5:38). The same applies to 2FA codes read from the inbox (5:41-5:55) and to a credit-card security code the user types into the server, not the chat (11:45-12:04).
5. **Quote-verified actions.** Before sending an email or acting, a separate "security checker" agent in a "dark room" (no internet, no tools, cannot see what the main agent read) is handed only the pending action and must pull the user's exact quote from the chat database. Server code string-matches that quote; if it does not match, Nod stops and asks (6:23-8:42). Default checker model = the same model; it can be swapped for a decision model (TypeSafe Jev) by setting an env var in the container and adding an API key (10:20-10:57). Because the user already said "send an email", no permission prompt was needed (7:06-7:22, 8:42).
6. Prompt-injection tests: a poisoned email and a hidden-instruction website. Nod ignored both even when told to obey (8:48-10:08); the first layer was fooled once by a website banner (Black Friday pop-up) being treated as instructions, and the checker flagged it (5:58-6:08, 10:11-10:16).
7. Memory: a separate memory agent (cheapest model of the chosen vendor, e.g. a "Luna" or "Haiku" tier) also in an isolation ward, must quote the user's statement from the database before writing a memory. This is aimed at memory poisoning. Memory page links each fact to the exact message (14:02-14:49).
8. Verdict: the host will not switch from Hermes/Claude Code; sees Nod as for non-tinkerers; research preview; the real value is the security pattern (12:50-13:44). The credit-card purchase did not complete (12:27-12:46).
9. He also built his own custom front end on top of Nod's open API "to visualise what is happening under the hood" (4:02-4:14); open source lets you put your own interface on it (13:48-13:58).

### Tools and techniques named

| Tool or technique | What it does | Timestamp |
|---|---|---|
| Nod (n8n Labs) | Open-source self-hosted personal agent; one chat, scheduled tasks, MCP, Telegram/WhatsApp, desktop | 0:00-3:38 |
| Pi | The open-source harness underneath Nod | 4:43-4:48 |
| Agent Browser (Vercel Labs) in a separate container | Browses and returns only text to the agent | 5:02-5:08 |
| Vault with server-side fill | Server fills passwords/2FA/card by matching the domain; agent is blind | 3:39-5:41, 11:45-12:04 |
| Composio | Connector layer for email and apps | 2:03 |
| Quote-verified checker ("dark room") | Isolated agent that must retrieve the user's exact words from the DB; code compares strings | 7:09-8:42 |
| Swap checker to TypeSafe Jev | Decision model as the guard; env var plus API key in the container; `docker compose up -d` | 10:20-10:57 |
| Quote-verified memory | Separate low-tier agent writes memory only after a verified quote | 14:02-14:49 |
| Telegram / WhatsApp / desktop clients | Same agent reachable from phone chat apps | 3:21-3:27 |
| "Automatic preparation" setting | Agent proactively prepares tasks without being asked | 3:29-3:37 |
| Schedules | Run tasks while the user is away | 3:14-3:16 |
| Hostinger AI router | Built-in provider choice for models | 2:23-2:36 |
| Usage page and memory audit trail | Shows every action; each memory links to its source moment | 14:44-14:52 |

### Ideas to build into our app

1. **Credential blindness for posting agents.** The agent that posts to Instagram/TikTok/YouTube/X never holds tokens or passwords; a server-side connector signs the request. We already run ZS Vault and the same pattern applies to platform OAuth tokens. (3:39-5:41) **(inferred link to our vault)**
2. **Quote-verified publish.** Before any publish, DM, comment reply or ad spend, a no-tools checker must find the user's matching instruction (or a pre-approved campaign rule) in a log; code does an exact comparison; otherwise ask on the phone. (7:09-8:42)
3. **Two-container browsing.** Any web research or trend scraping returns text only to the planning agent; untrusted pages cannot instruct the poster. (4:56-5:08)
4. **Treat page and DM content as data, not instructions.** Applies to comments, DMs and scraped captions the agents read. (9:45-9:51)
5. **Memory with provenance.** Brand voice, "never say X", audience facts stored only after a verified user quote, each linked to its source message. (14:02-14:49)
6. **Phone-first control surface.** Same agent via Telegram/WhatsApp/push plus an app. Approvals and quick edits via chat. (3:21-3:27)
7. **Scheduled and "automatic preparation" runs.** Agent prepares tomorrow's drafts overnight and presents them for one-tap approval. (3:14-3:37)
8. **Pluggable guard model** (default same model, optional decision model like Jev) as a config toggle. (10:20-10:57)
9. **Usage and action audit page** for every agent action. (14:49-14:52)
10. **Own-UI on top of an open API.** Build the agent as a service with a stable API so the mobile app is just one client. (4:02-4:14) **(inferred)**

---

## Video 4: "Motion Graphics Without Plugins: The New Claude Method"

- ID: 9XvKyoz6Nmo. Channel: Sanji Nai-Chien. Length 14:07. Uploaded 2026-08-04. Views 120,253.
- URL: https://www.youtube.com/watch?v=9XvKyoz6Nmo
- Transcript: YouTube native auto-captions (reliable). Chapters from the description.

### Summary

1. Claude Design (claude.ai/design) can produce motion graphics in minutes with no After Effects or keyframes, and can layer animated graphics on top of real footage synced word-by-word, exporting a finished MP4 (0:00-0:18, 6:45-7:00).
2. Economics he cites: 91% of businesses use video marketing; a professional animated explainer costs $3k-$15k per finished minute; median about $2,500 per minute; a single After Effects animation needs about 10 hours plus about 40 hours of tutorials (0:39-2:15, 11:03). All figures are the creator's claims.
3. Setup: create a **design system first** (brand name, one-line description, logo, fonts, or a style note like "bold, dark, premium, high contrast"), let it generate for about 5 minutes into a rulebook of colours, fonts, spacing and motion ideas; every later animation with that system attached stays consistent (3:04-4:24). Skipping this gives "generic output that looks cheap" (2:57-3:04).
4. **SVG logo trick:** convert a flat logo (JPEG/screenshot) to SVG using Recraft 4.1 vector mode on Higgsfield (the transcript says "Hexagon AI", which is a captioning error; the chapter list and context point to Higgsfield, **inferred**) so Claude Design can animate logo pieces rather than slide a flat image (3:28-3:55).
5. First animation: prompt "create a logo reveal animation that fits my brand" (4:35-4:40).
6. **Workflow 1, pure motion design:** script, then voiceover (recorded or AI), then a timestamped transcript, paste into Claude Design with "create full-screen motion graphics sync to this transcript"; it asks clarifying questions (layout, empty space) then returns scenes timed to words: icons pop on mention, charts draw themselves, text lands on the beat (5:01-5:54).
7. **Workflow 2, motion design on real footage:** upload a 20 s talking clip, give the transcript and the same design system; result has animated titles, labels and graphic elements layered on the video, synced per word, nothing covers the speaker's face; output is a finished MP4 ready to post from one prompt and one transcript (6:01-7:03).
8. Editing tools in Claude Design: tell it what to change in plain English with a timestamp; an **annotate button** (circle the problem region and type the fix); **tweaks** (ask it to build toggles for things like accent colour and animation speed so variants can be flipped without re-prompting); then Share -> export MP4 (7:03-7:38). Whole process 10-20 minutes (7:41-7:44).
9. Monetisation paths he teaches: Fiverr/Upwork (5 fictional brands = 5 demo gigs, undercut on price, compete on speed e.g. 24 h), faceless YouTube education channel (Claude script + AI voice + Claude Design full-screen graphics), and cold-outreach branded 15 s ad for local businesses made before contacting them, $300 for the ad and 4 per month (7:50-12:20). He suggests pairing with an AI video generator (HeyGen named) for generated footage then wrapping with animated text and CTA (12:56-13:16).

### Tools and techniques named

| Tool or technique | What it does | Timestamp |
|---|---|---|
| Claude Design (claude.ai/design) | Prompt-to-motion-graphics, animation template, exports MP4 | 0:00-0:11, 2:42-2:51 |
| Design system (brand rulebook) | Colours, fonts, spacing, motion rules reused across all outputs | 3:04-4:24 |
| Recraft 4.1 vector mode | Turns a flat logo into SVG so parts can be animated | 3:31-3:55 |
| Hexagon AI (as captioned) | Where Recraft is accessed; probably Higgsfield **(inferred)** | 3:31 |
| Timestamped transcript as animation script | Word-level times drive scene timing | 5:15-5:34 |
| Clarifying questions step | Agent asks layout and whitespace questions before generating | 5:36-5:41 |
| Motion on real footage | Overlay titles/labels per word, avoid the face, output a flattened MP4 | 6:01-7:03 |
| Plain-English edit with timestamp | Targeted fix instructions | 7:05-7:11 |
| Annotate (draw a circle + type) | Visual pointing for changes | 7:12-7:18 |
| Tweaks | Agent builds control toggles (accent colour, speed) | 7:20-7:30 |
| Meta Ad Library | Find local businesses already running ads | 11:27-11:35 |
| HeyGen | AI video generator suggested for footage under motion graphics | 12:56-13:05 |
| Fiverr, Upwork | Marketplaces for selling the output | 7:52-8:09 |

### Ideas to build into our app

1. **Brand design-system generation as onboarding.** Ask for brand name, one line, logo, fonts, or a style note; generate a rulebook (colours, fonts, spacing, motion rules) that every template and edit uses. (3:04-4:24)
2. **SVG logo conversion** so logos animate piece by piece in intros and outros. (3:28-3:55)
3. **Transcript-synced motion graphics on top of phone footage.** Take word-level timestamps from the user's clip; generate titles, labels, icons that pop on keywords; keep a face-safe region. This is the core "AI edits my phone video" feature. (6:01-7:03)
4. **Pure motion-design mode** for faceless content: script -> AI voice -> timed full-screen graphics. (5:01-5:54)
5. **Clarifying-question step** (layout, whitespace, tone) before the first render. (5:36-5:41)
6. **Three-way edit UI:** plain-English edit with a timestamp, tap-and-circle annotate on the preview frame, and agent-generated "tweak" toggles (accent colour, speed, caption style) that flip without re-prompting. This maps cleanly to a mobile touch-up editor. (7:03-7:30)
7. **One-prompt finished MP4** output, not an asset pack to assemble. (6:45-7:00)
8. **Ad-first outreach flow for agencies/local businesses** (pull brand from their website/socials, make the 15 s vertical ad first, send). Relevant if we sell to businesses. (11:40-12:10) **(inferred relevance)**
9. **Aspect-ratio presets for Reels/Stories.** (11:57-12:00)
10. **Pair with generative footage** then wrap with text, transitions and CTA. (12:56-13:16)

---

## Video 5: "I Vibe-Coded a $10K/Month business (This is My Exact Agent Setup)" (Devin pointed at t=268s onward)

- ID: nfNtWKVXlWQ. Channel: The Next New Thing (host Andrew Warner; guest Jon Gall, founder of Frontrun). Length 24:44. Uploaded 2026-11-23. Views 11,314.
- URL: https://www.youtube.com/watch?v=nfNtWKVXlWQ
- Transcript: Whisper (captions 429). Chapters from the description. Sponsor: Zapier.
- Devin's marked section (4:28 onward) is the Grok Bot agent team. Note the transcript spells the guest "John"; the description says "Jon Gall".

### Summary

1. Frontrun is a startup-discovery database and social feed for investors, reporters and sellers. The guest says it finds startups from signals of who investors follow, claims an average of 114 days before a funding round, and curated a network of more than 5,000 hand-picked X accounts as its moat (1:00-4:35). Plans: free, $100, $200 per month (5:01-5:11). Says $10K MRR in about 9 months, verified via TrustMRR connected to Stripe (0:20-0:38).
2. Build split: product code mainly written in Claude Code (terminal or desktop app) and pushed to production by hand; **Grok Bot is used to coordinate agents running the day-to-day business** (5:27-6:54).
3. **Agent team (the part to study):** one agent per role, each with skills and context.
   - **Content agent:** takes new funding rounds the system flagged early, writes tweets in the company's established format, and has packaged skills for recurring formats (for example "five stealth founders" card that queries his own software and tweets it) (6:54-8:39). It monitors the timeline, spots quote-tweet opportunities and reverse-engineers an anonymous "zero to 60 million" company from follow data, then produced a content card; that post reportedly got 20,000+ views (10:43-11:34). Posts on X and cross-posts to LinkedIn (8:39-8:53).
   - **UX agent:** tracks who enters the app and enriches sign-ups against the ICP (12:28-12:45).
   - **GTM agent:** daily cron of new followers on the company and personal X accounts, checks ICP (VC, angel...), drafts a thanks-for-following DM with a free trial or credits; also emails warm and lukewarm leads from trials (12:45-14:38).
   - **SEO agent:** at day end reads what was tweeted and auto-writes and publishes a blog post, which he says now gets cited by Claude/ChatGPT and drove inbound (17:00-17:49). Separate SEO "HQ" dashboard from DataForSEO data for backlinks, keyword rank and competitors (18:05-19:00).
   - **Scout agent:** crawls X rabbit holes to find more accounts to track and reverse-engineers missed rounds; **Clip agent:** video graphics; **CFO agent:** reads Mercury (API + MCP) and Stripe and the backend for spend, revenue and alerts (20:08-21:30).
4. Human-in-the-loop reality: outbound DMs and emails are drafted by the agent and the human still presses send, and he wishes for an auto mode with pre-granted permissions. The host complains Grok Bot keeps waiting for approval for days (14:38-15:46). Zapier MCP is suggested as the workaround (15:54-16:09).
5. The host shares a pattern of his own: an agent connected to meeting notes, Slack and email flags topics where he was "fired up" (cursing) and returns next day with his own words and a suggested angle, so he writes the post himself (9:58-10:37).
6. Grok Bot's claimed unique advantage: access to the X feed, for example "find tweets likely to go viral before they go viral" with an angle based on the user's meeting notes (11:47-12:17).
7. Idea-finding advice: build for your own pain (22:44-23:58).

### Tools and techniques named

| Tool or technique | What it does | Timestamp |
|---|---|---|
| Grok Bot (agent coordination) | Runs role agents for content, GTM, SEO, etc.; has X feed access | 5:27-6:54, 11:47-12:00 |
| Claude Code (terminal + desktop app) | Used to build and ship the actual product | 5:33-6:44 |
| Skills (per recurring content format) | Packaged recipe: query product data, render card, tweet | 8:12-8:39 |
| Content card generation | Image card from data (five stealth founders; follow-flow card) | 8:12-8:39, 11:14-11:23 |
| Timeline monitoring + quote-tweet agent | Watches X for relevant posts and drafts reactions | 10:49-11:07 |
| Reverse-engineering from follow data | Infers an unnamed company from who a poster follows | 11:07-11:17 |
| Cross-posting X to LinkedIn | One post, many platforms | 8:39-8:53 |
| GTM agent: daily follower cron + ICP check + DM draft | Outbound loop from social signal | 12:53-13:49 |
| Email follow-up to trial users | Same agent, email channel | 14:12-14:38 |
| SEO agent: tweets -> daily blog posts | Repurposes content to site for search and AI citations | 17:00-17:49 |
| DataForSEO + Claude-built dashboard | Rank/backlink/competitor tracking | 18:32-19:00 |
| Scout / Clip / CFO agents | Discovery, video graphics, finance | 20:08-21:30 |
| Mercury API/MCP, Stripe | Finance data for CFO agent | 21:13-21:30 |
| TrustMRR | Third-party verified revenue display | 0:20-0:38 |
| Zapier MCP | Pre-authorised actions to avoid agent approval stalls | 15:54-16:11 |

### Ideas to build into our app

1. **Role-based agent team** with fixed roles: Content, Trend/Scout, Growth/GTM, Analytics/CFO-style reporter, SEO/repurpose, Clip/video. Each has its own skills and tools and reports to one coordinator. (6:54-12:35, 20:08-21:30)
2. **Recurring content formats as skills** (named, reusable "card" or video templates the agent fills from live data). (8:12-8:39)
3. **Data-driven post generation from our own data** (milestones, stats, leaderboards) and **reverse-engineering from public signals** for trend commentary. (7:13-7:38, 11:07-11:23)
4. **Timeline/trend monitor that proposes reaction posts** (quote-post or stitch), with early-viral detection. (10:49-11:07, 11:47-12:17)
5. **Cross-post fan-out** from one master post to each platform's format. (8:39-8:53)
6. **Daily follower/commenter triage:** a cron reads new followers and comments, scores fit to the ICP, drafts a reply or DM with an offer. (12:53-13:49) This is also where the Video 3 security pattern applies (DMs are untrusted input).
7. **Repurposing pipeline:** each day's posts become a blog/newsletter entry for SEO and for being cited by AI answers. (17:00-17:49)
8. **Metrics feed back into the plan:** a "HQ" dashboard of rank/backlinks over time that the agent reads when planning next content. (18:05-19:00) **(inferred link to our feedback loop)**
9. **Approval design:** per-action drafts with one-tap send plus a "pre-approved rules" mode (allowed recipients/templates) so agents do not stall for days. (14:38-16:11)
10. **"Fired-up" capture:** record the user's raw talking (voice memos, meetings), detect high-emotion topics, and return next-day angles with their own quotes. (9:58-10:37) On a phone-first app this maps to voice memos and filming.
11. **Third-party verified results page** (TrustMRR-style) as a trust mechanic for any agency or case-study offering. (0:20-0:38) **(inferred)**

---

## Video 6: "Open Source projects guaranteed to grow your business" (Devin pointed at t=1108s onward)

- ID: -rcNy4nN2lM. Channel: The Next New Thing (Andrew Warner with co-host Jesse). Length 44:14. Uploaded 2026-11-19. Views 38,216.
- URL: https://www.youtube.com/watch?v=-rcNy4nN2lM
- Transcript: Whisper (captions 429). Chapters from the description. Sponsor: Zapier; Hyperagent plug at 8:43-10:33.
- Note on the file name: the ID starts with a hyphen, so use `./-rcNy4nN2lM.txt` in shell commands.
- Devin's marked section (18:28 onward) falls in the **Mautic** chapter (16:37-20:15, "Mautic: Open-source marketing automation") and runs through the "custom CRM agency", Plain, Zapier MCP/Papermark, GrowthBook, Formbricks and Meilisearch chapters.

### Summary

The video is a rapid review of open-source GitHub projects that agents can run, framed as both tools for your own business and "agency in a box" opportunities (0:00-0:34).

- **Sellbird** (0:38-2:55): agent that finds companies, the right person, checks email, writes cold messages and follows up; replaces a stack like Apollo plus an agent. Co-host's skepticism: lead quality, and inbox blindness if everyone does it (1:17-2:14). Suggestion: run the agent against a manual baseline "almost like an eval" before trusting it (2:40-3:00).
- **Marketing Skills** (Corey Haines; 3:05-6:42): marketing playbooks as agent skills (cold email, copywriting, competitor comparison pages). Competitor pages and geo-targeted programmatic landing pages ("Frontenac residents use...") are cheap tests; limits: no data connected means weaker programmatic SEO (5:12-6:40).
- **Novu** (6:43-8:36): win-back for failed payments or abandoned trials; framed as "selling money" (7:45-8:36). (Whisper "Novu"; chapter title says Novu.)
- **Hyperagent** (8:43-10:33): sponsor; team-grade agent with permissions, in Slack/iMessage/web; builds landing pages and demo videos.
- **Chatwoot** (10:36-14:20): unified inbox for Instagram, WhatsApp, web chat, email, SMS; self-hosted without per-seat pricing; can bring your own AI agent to reply. Example given: a fitness creator losing Instagram DMs (12:55-13:34).
- **Agency opportunity** (14:34-16:36, and around 25:00): host's method for setup is to paste the GitHub URL into an agent and ask it to set it up; the gap is people who cannot, so "install, host and customise open source for a vertical", like Shopify agencies (14:34-16:36). Open SEO's founder is pivoting to "hosting these repos" (15:06-15:17).
- **Mautic** (16:39-27:10, Devin's marked region from 18:28): open-source marketing automation, an alternative to Go High Level/HubSpot/ActiveCampaign. The host dislikes over-complicated automation builders: "you don't even need to do it; you just say, look, I want this to happen" (18:19-18:26, 23:25-23:30). The co-host asks who uses it and answers "people who want their agents to have more power" (22:47-22:57) and that the value is control, functionality and customisation rather than cost (23:08-23:12). He explains GitHub stars and forks as adoption signals (18:26-18:56). Agency pitch: "find you the open-source thing, completely customise it to your company, five times more powerful"; monthly retainer for changes; vertical example: marketing automation for dentists (missed 6-month appointment) (24:07-26:00). Custom CRM idea: a Ferrari dealership's CRM (26:20-27:05).
- **Plain** (27:10-31:20): agentic project management. Co-host argues interfaces are a relic and an agent should be a context layer in Slack and email that tells each person what matters, who needs a nudge, checks calendar capacity, and drafts the nudge (28:35-30:12).
- **Zapier MCP and Papermark** (31:23-34:05): Papermark is an open-source DocSend alternative with per-page time and repeat-view tracking; used as a buying-intent signal in deals (32:14-33:27).
- **GrowthBook** (34:06-36:55): open-source A/B testing. Key insight: tools are not the bottleneck; the missing piece is new ideas to test; a company that crawls competitors and adjacent companies as an idea source is mentioned (35:41-36:03). "You can't cut your way to growth": tools need to drive upside, not only lower cost (36:12-36:56).
- **Formbricks** (37:13-40:00): in-app micro-surveys ("why didn't you buy"); value is customer language reused in copy (39:19-39:50).
- **Meilisearch** (40:27-43:40): AI search on a site; co-host sceptical it matches enterprise search.

### Tools and techniques named

| Tool or technique | What it does | Timestamp |
|---|---|---|
| Sellbird | Agent that finds prospects, writes outreach, follows up | 0:38-1:12 |
| Run agent vs manual baseline "like an eval" | Validate output quality before trusting | 2:40-3:00 |
| Marketing Skills (Corey Haines) | Marketing playbooks as agent skills | 3:05-4:06 |
| Competitor comparison pages | Cheap SEO test pages | 3:41-3:56, 4:14-4:28 |
| Geo-targeted programmatic landers | Local-feel landing pages at low cost | 5:47-6:35 |
| Novu | Recover failed payments and lapsed trials | 6:43-8:36 |
| Hyperagent | Managed team agent in Slack/iMessage/web, builds pages and demo videos | 8:43-10:33 |
| Chatwoot | One inbox for Instagram, WhatsApp, chat, email, SMS, bring-your-own AI | 10:36-11:28 |
| Mautic | Open-source marketing automation, campaign builder, "say what you want" instead of building flows | 16:39-20:15, 23:25 |
| GitHub stars and forks | Adoption signals (forks = people making it their own) | 18:29-18:56 |
| Paste the repo URL into an agent to set it up | Setup method | 14:44-14:56, 20:03-20:12 |
| Plain | Agentic project management; the agent-as-context-layer argument | 27:10-31:20 |
| Papermark | Document view tracking as intent signal | 31:49-33:27 |
| GrowthBook | A/B testing; idea supply is the bottleneck | 34:06-36:55 |
| Formbricks | Subtle in-app surveys; mine customer language | 37:13-40:00 |
| Meilisearch | Typo-tolerant/AI search | 40:27-41:40 |
| Zapier MCP | Lets the agent connect to tools without burning tokens | 31:37-31:45 |

### Ideas to build into our app

1. **Campaign builder that takes a sentence, not a flow chart.** "Run a 2-week launch for X" yields a calendar of posts, a funnel (post -> DM/comment reply -> link -> follow-up) and triggers, without a node editor. (18:19-18:26, 23:25-23:30)
2. **Trigger rules from audience events** (new follower, comment keyword, profile visit, link click, lapsed fan): send a DM or reply, schedule a follow-up. (Mautic chapter 16:39-20:15) **(inferred mapping to social)**
3. **Win-back for lapsed engagers/clients** (inactive followers, expired subscriptions). (6:43-8:36)
4. **Unified inbox for all platforms with AI draft replies** (comments and DMs from IG, WhatsApp, TikTok, X) and a human-approve queue. (10:36-11:28, 12:55-13:34)
5. **Manual-baseline eval for agents:** before enabling an auto-agent, compare its output to what the human does on 10 items and show the gap. Also useful as the quality gate for our editing and caption agents. (2:40-3:00)
6. **Competitor/idea mining as an input to testing.** A/B testing needs ideas; the agent crawls competitors and adjacent accounts to propose test variants (hooks, covers, formats) and then runs the tests. (35:41-36:03, 36:12-36:56) This is the "analytics that feed back" loop.
7. **Intent-signal tracking:** per-asset and per-link engagement depth (like page-by-page time) to qualify warm leads. (31:49-33:27)
8. **In-app micro-surveys / comment mining for customer language**, feeding hooks and captions. (37:13-39:50)
9. **Skills library of marketing playbooks** (cold email, copywriting, comparisons) installable into our agents; "hand the agent a link and it sets up". (3:05-4:06, 14:44-14:56)
10. **Agent as context layer rather than a dashboard:** push "here is what matters today, here is the nudge I drafted" to the phone instead of making the user visit a board. (28:35-30:12)
11. **Services angle for us (agency mode):** vertical packs (dentist, restaurant, fitness) with pre-tuned campaigns, since the video argues the gap is people who will not set tools up. (14:34-16:36, 24:07-26:00) **(inferred relevance)**
12. **Trust the user's language, not "AI polish":** the host stresses choosing the right model and context rather than a prettier UI. Generic AI output is the main weakness named in several places (4:52-5:12).

---

## Feature ideas across all six videos (merged, deduplicated, ranked)

Ranking rule: number of videos that back it (V1-V6) first, then strength (a demonstrated working workflow outranks a passing mention). "Strength" is my judgment from the transcripts.

| Rank | Feature | Backed by | Strength and notes |
|---|---|---|---|
| 1 | **Brand kit / design system generated once, applied to every output** (colours, fonts, spacing, motion rules, logo as SVG, "one look") | V4 (core method), V1 (template made once, words and pictures swapped, 7:22-7:43), V2 (consistent caption/brand bug), V6 (4:52 on generic output) | Strong. V4 says skipping it gives "cheap-looking" output. |
| 2 | **Role-based agent team with a coordinator** (content, trend scout, growth/DM, SEO/repurpose, analytics, clip) each with skills | V5 (core), V6 (Sellbird, Marketing Skills, Hyperagent), V3 (separate agents per job: browser, checker, memory) | Strong. V5 is a working business. |
| 3 | **AI critic/preflight score with per-slide or per-beat verdicts before posting** (cover/hook 1-second test, reason to continue, cut filler) | V1 (core), V6 (manual baseline "eval"), V3 (checker agent pattern) | Strong. V1 shows scores and a concrete fix. |
| 4 | **Transcript-synced motion graphics and captions on phone footage** (word-timed key-word boxes, face-safe layout, icons/charts on mention, B-roll metaphors) | V4 (demonstrated), V2 (style reference shot by shot) | Strong. Together they give both the engine and the look. |
| 5 | **Touch-up editor with three inputs: plain-English edit with timestamp, circle-to-annotate, agent-made toggles** | V4 (7:03-7:30), V1 (re-test variants) | Medium-strong; maps well to mobile. |
| 6 | **Safe approvals and credential blindness** (agent never holds tokens; quote-verified or pre-approved-rule publishing; DM/comment content treated as untrusted data; audit log) | V3 (core), V5 (approval pain and Zapier workaround), V6 (Zapier MCP) | Strong for trust. Also fits our ZS Vault. |
| 7 | **Variant generation + AI winner pick + performance feedback** (6 covers, 3 remakes, A/B tests; competitor mining for ideas) | V1 (6 backgrounds, 3 remakes), V6 (GrowthBook: ideas are the bottleneck), V5 (SEO HQ dashboard) | Medium-strong. This is the learning loop. |
| 8 | **Metrics that match platform signals** (shares/sends, saves, swipe depth, non-follower reach; time-to-first-comment; intent depth) | V1 (core), V6 (Papermark depth), V5 (rank/backlinks dashboard) | Medium-strong. |
| 9 | **Trend and timeline monitor that proposes reaction posts and early-viral picks** | V5 (monitoring, "before they go viral"), V1 (swipe file, learn from best post) | Medium. |
| 10 | **Unified inbox with AI-drafted replies and approve queue; follower/commenter triage with ICP score and offer DM** | V6 (Chatwoot), V5 (GTM agent) | Medium. |
| 11 | **Campaign planner from one sentence with event triggers and follow-ups** | V6 (Mautic "just say what you want"), V5 (daily crons), V1 (weekly schedule) | Medium. |
| 12 | **Hook-reel auto-assembly for long recordings** (pick best bites, order thesis-to-payoff, cold open, disclaimer/lower-third templates) | V2 (shot-by-shot), V4 (editing for retention implied) | Medium; narrow to intro editing. |
| 13 | **Reference-first asset generation** (real reference photos, cutouts, panorama carousel, text-fidelity check after upscale) | V1 | Medium, one source but concrete. |
| 14 | **Repurposing and cross-posting** (one master post to each platform, daily post to blog/newsletter for search and AI citation) | V5 (X to LinkedIn, tweets to blog), V4 (Reels/Stories sizing), V1 (caption line one as second hook) | Medium. |
| 15 | **Content-format skills library** (named recurring formats the agent fills from data; playbook skills) | V5 (stealth-founders card), V6 (Marketing Skills) | Medium. |
| 16 | **Scheduled overnight preparation with one-tap morning approval; phone chat control (Telegram/WhatsApp style)** | V3 (schedules, automatic preparation, Telegram/WhatsApp), V5 (daily crons) | Medium. |
| 17 | **"Fired-up" capture from voice and meetings with next-day angle suggestions** | V5 (host's own agent) | Weak-medium (one source) but a very natural fit for phone filming. |
| 18 | **Batch workflow and swipe file** (ideas list, 3-4 pieces per sitting, templates, schedule you can keep) | V1 | Medium (one source, many specifics). |
| 19 | **Memory with provenance** (brand voice and audience facts saved only from verified user statements) | V3 | Weak-medium; important for trust. |
| 20 | **Agency mode:** vertical packs and "make the ad before you pitch" | V4 (local business ad flow), V6 (agency-in-a-box) | Weak-medium; business model idea, not core product. |

### Cross-cutting lessons

- Three videos (V1, V4, V6) independently warn that generic AI output is the failure mode; the fix named is brand rules plus real references plus human taste checks. **(synthesis)**
- Every working workflow in these videos still has a human at the approval step (V5 sends, V3 card entry, V1 text proofreading). Plan for fast phone approvals rather than full autonomy at launch. **(synthesis)**
- The rubric (V1's 35 checks) and the harness (V3's checker) are the same idea twice: a separate, narrow judge that cannot be talked out of its job. We can use one judge service for quality and another for safety. **(inferred)**

### Gaps and caveats

- Whisper `base.en` transcripts for V1, V3, V5, V6 contain mishearings and no punctuation guarantees; numbers like "$100" vs "$10" and product names should be checked against the linked pages before building. I normalised names only where the descriptions or chapter titles confirm them.
- Video 2 was analysed at 640x360 for 90 s only, so fine type details and exact fonts cannot be named. Font identities are not given.
- Timestamps for V1, V3, V5, V6 are Whisper segment starts (typically accurate to a few seconds).
- None of the product claims (revenue, saves, savings, 114-day lead time) were independently checked.
