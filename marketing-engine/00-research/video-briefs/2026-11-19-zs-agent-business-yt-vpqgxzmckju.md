# Research brief: "I Made a Free Grok Bot (Open Source, No Limits)"

Note on terms: this brief uses the transcript's own spelling. The auto-captions write "Grokbot" / "Grogbot" / "Rockbot" for the bot being replaced, and "Mousebot" / "Mouse Bot" / "Mousebot.com" / "Super Mouse team" for the new project. The captions may mis-transcribe both names. "OpenMouse" is never said.

## Source
- Title: I Made a Free Grok Bot (Open Source, No Limits)
- Channel: The Next New Thing (host; unnamed in transcript). Sponsor read at 00:48: "Presented by Zapier, the AI automation company".
- URL: https://www.youtube.com/watch?v=vPQGXZMCkJU
- Length: 20:48. Format: host interviews the project's creator, who demos the app on screen.
- Guest: the creator, addressed as "Milind" (00:51), "Melinda" (20:22) and "Malin" (06:12); the captions disagree. He says he was a data scientist in a previous job (13:03).
- Transcript: auto-captions, local copy /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/yt/vPQGXZMCkJU.txt. No frames were reviewed, so on-screen URLs, logos and spelling are unknown.
- Brief written 2026-11-19.

## TL;DR
The video demos "Mousebot", an open-core, open-source alternative to "Grokbot". It runs multiple agents, each with its own cloud Linux VM, and it can also control the user's own computer. It is bring-your-own-model (the demo shows Claude Sonnet 5, Codex, Open Code free models such as GLM, and Anti-Gravity), with per-bot and per-thread model choice, a drag-and-drop calendar scheduler, an agent inbox, mobile apps, team workspaces and a one-click import from Grokbot. It is free to self-host (Mac mini or VPS). The creator sells a hosted cloud plan (a "$15 or higher" figure is mentioned) and a team plan ($40 base, $20 per extra member). No GitHub URL, repo name or install command is spoken; the host says links are "below".

## Key claims
- 00:01 Grokbot users are hitting usage limits and paying more, so someone open-sourced an alternative with "superpowers" Grokbot never had.
- 00:11 The project supports multiple agents, each with its own computer, and agents can do work on the user's own computer.
- 00:24 An agent can talk with multiple people on your team.
- 00:26 Bring your own model: Claude, ChatGPT, open-source models.
- 00:40 The project is called "Mousebot" and "was a top trending project on GitHub last week".
- 01:04 Each agent can have a cloud VM, described as a Linux machine, with a browser, files and a screen. The user or the agents can control it. The host says it can log into websites and "buy things for me", and the guest answers "Yes" (01:27).
- 01:55 Unlike its own VM, the bot can control the user's actual computer. Demo: "open up Blender on my laptop" (02:04-02:23); it opened Blender. The host notes (02:10) it needs permission and does not do it out of the box.
- 02:31 The demo uses Claude Sonnet 5. The model picker lets you sign into any provider subscription you have. Settings has a "setup / sign in" button per provider.
- 02:53 You can sign in to Open Code and use all its free models, and to Anti-Gravity.
- 03:21 Open Code models "cost really less". Complaints about Grokbot usage limits are "all over Twitter". The guest says this "enables you to get like almost infinite usage" because there are so many models to choose from. He suggests Open Code and GLM.
- 03:51 Anti-Gravity is "one of the most popular models that our users use", "free" (04:05). Claims: the Google ADE (IDE) "is not that great as of now", but the models are decent at repetitive tasks and "excellent at computer use", "one of the best at computer use" (04:17-04:31).
- 04:52 Models switch per bot. Each bot can have multiple threads, and each thread can have its own model (05:42). The host contrasts this with Grokbot and others, where all conversations get "squeezed into one chat" (05:16).
- 06:19 Calendar view: the guest says he hasn't seen it in other apps. Drag an agent onto a time slot to schedule a recurring job, for example an "email bot" that emails a person on Thursday at 6:00 p.m. (06:49-07:08). A list view of the same routines lets you switch them on and off (07:24-07:39). You can also ask the main bot to schedule events and see them on the calendar (07:16).
- 07:39 Inbox: an "email inbox for the agents" for approvals, decisions and other messages (07:58-08:16). The host says "tasks" are for when the agent is stuck and needs the user.
- 08:28 Mobile apps exist for iPhone (App Store) and Android. Pair with a QR code via "phone and devices, pair a phone" (08:35-08:47).
- 09:03 There is a cloud plan. It is also "super easy to self host on your Mac minis, on your VPS", where it runs 24/7 (09:09-09:19).
- 09:19 The host says a "five or $10 a month plan" hosts it in the cloud (this is the host's wording, in the middle of a recap). The guest confirms "Correct", and says "we host it for you" and it "spins up a server for you" (09:53-10:00).
- 10:06 The host says that to use it free you "just go to GitHub or to your site, download this for free, run it myself". Hosted by the creator is "15 bucks or higher" (10:14-10:19).
- 10:41 QA demo: the guest spins up 10 bots in parallel, grouped in a "QA testing department". He tags the department with "test the mousebot.com website". All 10 receive the prompt, operate the browser, try to break the site and each produce a report (10:48-11:18). He says this replaces a team that used to test full-time.
- 11:44 The host suggests other parallel uses, such as several agents shopping across sites.
- 12:00 There is an org-chart style "infinite map" view of the bot hierarchy. For example a "chief of staff" bot has bots under it. You can drag a bot from one department to another (12:15-12:38).
- 12:43 Standard connectors at the bottom left, for example Notion and Gmail.
- 13:03 Big data: the guest says there is no tool where he can talk to his data. He drops in a big CSV or Excel file, chats with it and makes charts. Demo: "pulling 1 million rows of data from the internet", which the bot downloads locally, analyzes locally and plots in the chat (13:35-13:55). It works for dashboards, and a dashboard can be published as a website on a live URL (14:00).
- 14:18 Publishing needs a Netlify API key ("introduced very recently"), or Cloudflare for simple web pages. The guest says there is a Cloudflare connection and a Netlify connection.
- 15:02 Left rail: local workspace, cloud workspace and a team workspace. The guest has onboarded his team (humans and bots) to it.
- 15:37 Team mode: share a configured bot (MCP and other connections included) with the team. Demo: new bot, click "share", and "everyone in Super Mouse team can now use it" (15:50-16:03).
- 16:05 The host says "when I saw Duet, I felt like this is what Duet should have created", and calls Duet's single agent from Cloud "shocking underpowered". The guest does not respond.
- 16:25 Humans and agents together in a Slack-like experience is harder to self-set-up, so the paid plan is for that. The guest: "the code for it is obviously open source. We are open core" (16:42-16:47).
- 16:47 Team plan: "$20 per new member" on "the base price of $40 which already includes like two people".
- 17:27 Clicking "plus" connects your own server. Settings, then Devices, has a Tailscale connection. Install Tailscale, create a private network, install Mousebot on each device, then control the devices using agents and sign in to subscriptions on all of them (17:46-18:27).
- 18:30 Onboarding from Grokbot: "move from Grokbot". Either connect to Grokbot directly, or copy a message, paste it into Grokbot, get a file and upload it (18:52-19:11). All bots are then moved.
- 19:14 The host says the Grokbot team gives a zip file with all your data.
- 19:40 Templates: open-source bot templates that people publish in a separate GitHub repo (social media manager bots, QA tester bots) and import from GitHub (19:45-20:16).
- 20:19 The host says the guest's goal is more GitHub stars, and gives a link to the repo and to the site below the video.

## Concepts & definitions
- Grokbot (captions; also "Grogbot", "Rockbot"): the commercial bot being replaced. The video says it has usage limits, a single conversation thread per bot, one agent, no control of the user's own computer unless permitted, and a data-export zip.
- Mousebot (captions; also "Mouse Bot"): the open-source, open-core multi-agent app. Also referenced as "mousebot.com" and "Super Mouse team".
- Bot / agent: one configured assistant. Each bot can have its own cloud VM, model and threads, and can be shared with a team.
- Thread (sub-chat): a separate conversation inside a bot, each with its own model.
- Department / hierarchy: a group of bots shown under a parent such as a "chief of staff" or a "QA testing department" (10 bots).
- Calendar view and routines: the drag-and-drop scheduler that creates recurring agent jobs, plus a list view with on/off toggles.
- Inbox: where agents ask the human for approvals or decisions.
- Cloud VM: a Linux machine per agent, with a browser, files and a screen.
- Workspaces: local, cloud and team.
- Open core: the code is open source, and the paid plans cover hosting and team features.
- Tailscale: a private network of the user's own devices, used to link several machines running the app.
- Templates: community bot definitions in a separate GitHub repo.

## Evidence & examples cited
- Live demo, "open up Blender on my laptop" (02:04-02:23): the host sees Blender bounce in the dock and open.
- Live demo, schedule an "email bot" to "Email Andrew about the meeting" on Thursday at 6 p.m. (06:49-07:08).
- Live demo, QA department of 10 bots testing mousebot.com in parallel with a shared prompt (10:41-11:18). The final reports are not shown in the transcript.
- Live demo, 1 million rows of data pulled from the internet, analyzed locally and plotted (13:35-13:55).
- Live demo, creating a bot and sharing it with the team (15:50-16:03).
- Popularity: "top trending project on GitHub last week" (00:43). No star count or date is given.
- Usage-limit complaints on Twitter (03:28), anecdotal.
- Pricing figures (see claims above): "five or $10 a month" (09:19, host), "15 bucks or higher" (10:19, host), team plan $40 base with 2 people and $20 per additional member (16:53-17:02, guest).
- The host says he tried Codex exclusively and is "pretty new at it" (03:05).

## Resources mentioned
Project and hosting
- Mousebot (captions: "Mousebot", "Mouse Bot"), site "mousebot.com" (spoken at 10:56 as the site under test; the host also says the creator has "his site" to download from, 20:33). No GitHub URL, owner or repo name is spoken. The host says links are below the video; the description was not captured.
- A separate GitHub repo for community bot templates (name not given).
- Mobile apps: iPhone App Store and Android (store names or URLs not given).
- Cloud/hosted Mousebot plan; team plan.
- "Duet" (named once, 16:05, host comparison). Not described further.

Models and providers named
- Claude Sonnet 5 (demo default, 02:28); Claude generally (00:30, 04:42, suggested for writing).
- Codex (host's current use; suggested for development, 04:44).
- ChatGPT (00:30).
- Open Code (free models), GLM (suggested, 03:48).
- Anti-Gravity, with "Google anti-gravity models" (free; good at computer use).
- "Most of the providers that are popular ones" are supported via setup/sign-in (02:43).

Tools, connectors and services
- Zapier (sponsor, 00:48).
- Notion, Gmail (connectors, 12:47).
- Netlify (API key, publish apps), Cloudflare (simple pages).
- Tailscale (private network).
- Discord: the host lists it with remote hosting and Tailscale (17:12), but the guest never discusses it.
- Blender (demo app).
- MCP connections (15:41).
- Mac mini and VPS (self-host targets).

Install commands: none spoken.

## Notable quotes
- 00:03 "someone open sourced an alternative and they gave it superpowers that Grokbot never had."
- 00:40 "It's called Mousebot. It was a top trending project on GitHub last week."
- 03:36 "this basically enables you to get like almost infinite usage because there are so many models, so many options you choose from"
- 04:28 "the Google anti-gravity models are excellent at computer use."
- 06:22 "this is something we created and I haven't seen in any of the other applications" (calendar view)
- 09:14 "...install Mousebot on it and it just keeps running 24/7."
- 10:48 "I can spin up 10 bots in parallel and ask all of them to do testing for me..."
- 13:26 "no tool where I can talk to my data" (summary of 13:15-13:21)
- 16:42 "the code for it is obviously open source. We are open core."
- 16:53 "It's $20 per new member that you add in the team on the base price of $40 which already includes like two people."
- 18:15 "You install Tailscale. You create a private network which no one else can tap into."
- 20:19 Host: the creator "said you know I want more people paying attention to this repo on GitHub."

## Open questions / follow-ups
- Exact project name and spelling. The captions give "Mousebot". The owner's guess "OpenMouse" is not in the transcript. Check the video description or the pinned comment for the real link, and check the on-screen text.
- Repo URL, owner, license and stars. The transcript gives none. The video text says "open core" and "open source", but the license is not stated.
- Install method: not spoken (no npm, brew, docker or script). Check the repo README. Platforms known from the video: a Mac app (the Blender demo runs on a laptop), a Linux VPS, iOS and Android.
- What "Grokbot" is. Is "Grokbot" the captions' rendering of a different product name? Verify against the video title, which does say "Grok Bot".
- Whether "free" holds: Open Code free models and Anti-Gravity are called free, but rate limits, terms and account rules for those providers are not covered. "No limits" in the title is not supported beyond "almost infinite usage".
- What the cloud plan actually costs: "$5 or $10 a month" (host, in a recap about VPS hosting), "$15 or higher" (host), team "$40 base + $20 per extra member". These are not reconciled in the video.
- How computer control is permitted and sandboxed ("you need to give it permission", 02:10), and how "buy things for me" (01:22) is gated.
- Security: shared bots with MCP connections (15:41), Tailscale-linked devices and a QR-pairing mobile app. The video does not discuss the risks.
- The QA run output was not shown. Does a 10-bot parallel run hit provider limits or cost?
- Mapping to our needs: multi-agent departments with per-bot models, a scheduler and a team inbox are possible fits. Compare with the current setup (Grok Bot, T3, Plane) before adopting.

## Install and setup, step by step
The transcript does not contain an install guide. The steps below are only what the video states or shows. Anything marked NOT STATED is a gap to fill from the repo or site, not something to guess.

Name and location
1. Project name as said: "Mousebot" (also "Mouse Bot"); site "mousebot.com". Exact GitHub org/repo path: NOT STATED. URL: NOT STATED (host says link is below the video, 20:25-20:33). Template repo: separate GitHub repo, name NOT STATED.

Get it
2. Options the host names (10:06-10:14): download from GitHub or from the creator's site, run it yourself for free. Or pay the creator to host it (see below).
3. Install commands, package manager, runtime and OS requirements: NOT STATED. Shown on screen: a desktop app that controls the laptop (macOS/Windows/Linux not specified), a Linux cloud VM per agent, iPhone and Android apps.

Self-host 24/7
4. Install Mousebot on a Mac mini or a VPS ("buy a VPS and install Mousebot on it", 09:09-09:19). It then runs continuously. Hardware or VPS sizing: NOT STATED.

Configure models and providers (02:31-03:00, 04:52)
5. Open the model picker, then Settings. For each provider click "setup" and sign in with your own subscription. Named in the video: Claude (Sonnet 5 in the demo), Codex/ChatGPT, Open Code (free models, GLM), Anti-Gravity (free). Paid API keys for these are not mentioned; the flow shown is subscription sign-in.
6. Choose a model per bot. Create several threads under a bot and set a model per thread.
7. Suggested split from the host (04:35-04:44): Anti-Gravity for computer use, Claude for writing, Codex for development.

Computer control
8. Give the bot permission to control your computer (02:10); it is not on out of the box. Exact setting name: NOT STATED. Test prompt used: "open up Blender on my laptop".

Agents, schedules, inbox
9. Create bots (agents). Each can have a cloud VM (a plus control connects your own server, 17:27). Group bots under a parent, for example a "chief of staff" or a department.
10. Calendar view: drag a bot onto a day/time, add the prompt, click Save to create the recurring routine. Toggle routines on and off in the list view. You can also ask the main bot to schedule jobs.
11. Inbox: approve or decide on messages that agents send you.

Connectors and publishing
12. Connect services from the bottom-left connectors (Notion, Gmail shown). MCP connections are mentioned (15:41). Setup steps: NOT STATED.
13. To publish a dashboard or app to a live URL: add a Netlify API key (14:22-14:30), or use the Cloudflare connection for simple pages.

Mobile
14. Install the iPhone or Android app. On the desktop go to Settings, Devices ("phone and devices"), choose "pair a phone/device", and scan the QR code (08:35-08:47). Do not show that QR code publicly; anyone who scans it can control your agents (08:47).

Multiple devices
15. Install Tailscale on every device, create your private network, install Mousebot on each device, then manage and control them from the app (Settings, Devices, Tailscale; 17:40-18:27). Tailscale account and key steps: NOT STATED.

Migrate from Grokbot
16. Use "move from Grokbot": either connect to Grokbot directly, or copy the message the app provides, paste it into Grokbot, take the file it returns and upload it to Mousebot (18:52-19:11).

Teams (paid)
17. Team workspace: create a bot, click "share", and team members can use it (15:50-16:03). Team plan: $40 base including two people, $20 per extra member.

Hosted option (paid)
18. Buy the hosted plan and the creator spins up a server for you. Price: "15 bucks or higher" per the host (10:19); an earlier "five or $10 a month" line (09:19) is ambiguous.

Features summary (all from the video)
- Multiple agents with hierarchy and org-chart map view
- Per-agent cloud Linux VM with browser, files and screen
- Control of the user's own computer (permission needed)
- Bring-your-own model, per bot and per thread; subscription sign-in for each provider
- Calendar scheduler and routines list
- Agent inbox for approvals
- iOS and Android apps with QR pairing
- Self-host on Mac mini or VPS; optional hosted cloud plan
- Parallel bot departments (QA test demo with 10 bots)
- Local data analysis and charting (1M rows demo); publish to a live URL via Netlify or Cloudflare
- Connectors (Notion, Gmail) and MCP
- Local, cloud and team workspaces; bot sharing with a team (humans and bots)
- Tailscale-based multi-device networking
- Import from Grokbot
- Community bot templates in a GitHub repo

Costs summary: software free to self-host. Model costs are your own subscriptions, or the free Open Code and Anti-Gravity models. Optional paid hosted and team plans as listed.
