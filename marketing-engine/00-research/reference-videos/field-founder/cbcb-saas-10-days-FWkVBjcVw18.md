# CyberBlueCollarBrandon, "I build my SaaS in 10 days (Build in Public, No Fluff)" (YouTube, long form)

Study only. Local media file (git-ignored): `media/cbcb-saas-10-days.mp4`. Local transcript (git-ignored): `media/cbcb-saas-10-days.transcript.txt`. Do not republish or re-upload. We reuse techniques, not content.

## Source and real metadata (yt-dlp, pulled 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=FWkVBjcVw18 |
| Creator | CyberBlueCollarBrandon (1,800 subscribers at pull time) |
| Views / likes / comments | 67,925 / 2,278 / 114 (likes 3.35% of views, comments 0.17%) |
| Uploaded | 2026-01-30 |
| Duration | 734 s (12:14); 1920x1080, 50 fps, AV1 video + Opus stereo audio |
| Category / tags | Science & Technology; "build in public", "indie dev", "how to build apps with ai", "ship your code fast" |
| Chapters | 16 creator-set chapters (list in the structure table) |
| Why it is in the set | About 174x the median of the channel's last 22 uploads (median 390 views, from the earlier channel scan). A true outlier for a tiny channel. Solo build-in-public sprint told day by day. |
| Transcript | YouTube captions returned HTTP 429 on every pull (yt-dlp and the watch script with `--no-whisper`, about 8 tries over 20 min). Fallback: local `faster-whisper small.en` (free, on this Mac, no API, no credits) on the downloaded audio. It mishears some proper nouns ("Superbase" is Supabase, "captiongemwizard" is CaptionGenWizard, "text stack" is tech stack). Quotes below are short and only where load-bearing. |

## Verdict in one line
It is a faceless voice-over over real phone footage of one ultrawide monitor, cut at about 2.5 s a shot, with a "day N" pill that restarts the story every 30 to 50 s and a meme sting on almost every joke. It is not clever editing. It works because every day has a problem, a fix, a mood, and a number the viewer can check.

## Hook, 0 to 3 s (and the 4 to 7 s flash)
- Words (spoken, 0.0 to 7.2 s): "I just turned an idea into a SaaS in 10 days, and in this video, I'll show you exactly how I did it." The claim and the number are the first thing said. No greeting, no channel name.
- Visual, 0.0 to 0.5 s: pure black first frame (a clean start, no logo).
- Visual, 0.5 to 3.0 s: four lines of white condensed all-caps text, left half of frame, blur-in line by line about 0.5 s apart: "I JUST TURNED / AN IDEA INTO / A SAAS IN / 10 DAYS." The letters are filled with a faint grey-blue code texture (footage shows through the text). The right half stays black.
- 3.0 to 4.0 s: the text dissolves over live footage of a curved monitor full of code.
- 4.0 to 7.2 s, the flash-forward: six cuts in 3 s (4.6, 5.2, 5.5, 6.0, 6.2, 7.2). Each cut is a different monitor shot with a white "day N" pill: day 1, day 4, one clean shot, day 8, day 10 (the last one is a dim pill that fades up). A zoom-blur whip at about 7.0 s drops into a dark YouTube feed.
- Reading: the hook is a promise plus a preview of the whole arc (days 1 to 10 in 3 s). The viewer sees "this goes somewhere" before the premise starts. No face. No music sting (see Sound).
- Frames: `t001_5.jpg` (title), `t004_5.jpg` (day 1 flash).

## Structure, beat by beat
Chapter times are the creator's own YouTube chapters (from yt-dlp `chapters`). Beat notes are from frames and the transcript.

| Time | Chapter | Beat | What you see |
|---|---|---|---|
| 0-7 | Intro | Hook | Title text, then the day-pill flash montage, whip into the next scene. |
| 7-44 | Intro | The problem | "Videos say they built an app in 3 days but skip the how." Screen captures of other creators' videos and a payment-tweet as evidence; an animated path of map pins runs over a blurred feed; a typed quote card, "I had an idea ... used AI" (the line he is arguing against), types in with a caret. |
| 44-80 | Intro | The promise and the rules | "I built a full SaaS in 10 days" types on a black card. Pitch: day by day, from scratch to launch, with only minimal tech detail. Cartoon avatar pops in. Stay-till-the-end line. A short montage with handwritten "Days 1 / 3 / 5 / 6 / 8" and a "Launch Day" pill previews the whole run again. |
| 80-136 | What I Built | The product and why | Captioning service for his own n8n video automation. Footage: a browser with the app, then a node-graph of his n8n workflow, then the product pricing/landing pages. Disclosure: side project on weeknights and Saturdays only. |
| 136-168 | Background & Tech Stack | The stack, with a gag | "TECH STACK:" heading types on a dark grid; a white rounded box fills with three logo tiles (AWS backend, Next frontend, Supabase auth) and a "$0.00" ticket. A mis-spoken "text stack" gag ("just kidding") is the one place the VO jokes at itself in the setup. |
| 168-217 | Day 1 | Reuse two old projects | Phone shot of monitor; small architecture cards pop on the footage ("Backend Server", "Static Site to API Gateway to Lambda") while the background goes soft. |
| 217-256 | Day 2 | Integrate, fake testing | Day pill arrives with a vertical-slit wipe (black bars, a thin white line, footage opens either side). Card "Serverless Backend / REPO 1 to REPO 2" swaps text in place. A reaction-meme clip lands on "thank you very much" at about 235 s. |
| 256-303 | Day 3 | Migrate to Next.js, it breaks | Fast whip-pan footage of the monitor while the migration breaks. The end of the day ends on a 1 to 2 s full-frame reaction clip (302 to 303 s) on the spoken "Nice." |
| 303-351 | Day 4 | Frontend "cheat day", pick auth | Day pill arrives over a whip-pan. Three-logo row (Cognito / Supabase / Firebase) pops on the footage; "SHIP FAST" cartoon meme on "ship fast"; "decisions decisions" baby meme on the 20-minute pro/con list. |
| 351-397 | Day 5 | Plan back-end architecture | Day pill on a dark grid card; three-word label strip "client site / backend / user auth". A cartoon-avatar "I GOT YOU" meme card plays on the "my AI pal" line (about 375 s). |
| 397-433 | Day 6 | Everything breaks again | "User Module" label with two arrows to "User Access (credit)" and "Guest Access (limited)", drawn on over the footage. A tech-news style S3-outage tweet clip, with workers raising hands in a server room, lands on "no 3 a.m. paging like AWS devs". |
| 433-480 | Day 7 | Saturday debug marathon, frustration | Retro Google-search clip with a VCR overlay (REC counter, about 455 s), then a laughing-man reaction clip. Running gag begins: "glad I didn't start my startup on day two." |
| 480-517 | Day 8 | Security tightening breaks download | "Delete System32?" stack of Windows XP error popups on the "broke the download feature" beat. The running gag returns ("glad again I did not open my startup yesterday"). |
| 517-545 | Day 9 | Over-polish | Pill arrives on pillarboxed footage. A cartoon reaction clip, a sweating-cat sticker bottom-right, then a full black card: `" Don't over-polish early prototypes "` types on in the middle of the frame, caret blinking, as the mantra. |
| 545-573 | Launch Day | CI/CD, domain, routing | Dark Google search gag; "Finding Trolls" game-queue screen as a punchline; day pill ("day 10") sits over a pillarboxed shot. |
| 573-601 | Demo | The reveal, about 19 s with no talking | The one wordless stretch. Phone shots of the live site loading in the browser URL bar, sign-in page, dashboard "Playground / API / Usage". Only repeating click/tick sounds (see Sound). The finished product is the payoff, not a line of VO. |
| 601-696 | Cost Analysis | The promised number | "COST ANALYSIS:" heading on grid; five coloured service tiles (CloudFront, S3, DynamoDB, Lambda, Supabase) appear one by one and then zoom to their own screen-recording of the pricing page, each with a blue hand-drawn highlight box on the exact line. The cost payoff was teased at 65 to 75 s and 150 s as a blurred, unreadable preview of the same tiles. |
| 696-734 | Outro | CTA | "Like, check out my other projects, subscribe." An animated avatar + thumbs-up + red SUBSCRIBE + bell lower-third plays over the app demo (it clicks to "SUBSCRIBED" and the bell rings). A video-player overlay plays the app's own caption render. Hard cut to black at about 733 s. No end card. |

Day lengths (from chapters): 49, 39, 47, 48, 46, 36, 47, 37, 28 s, then Launch Day 28 s. Every day runs 28 to 49 s, so the viewer never goes more than about 50 s without a pill and a fresh day-state.

## Shot count and rhythm
- ffmpeg `select='gt(scene,0.3)'` found 299 cuts, so 300 shots in 734.4 s.
- Shot length: mean 2.45 s, median 1.27 s, longest 41.2 s, shortest 0.02 s.
- Distribution: 88 shots under 0.5 s, 46 from 0.5 to 1 s, 50 from 1 to 2 s, 70 from 2 to 4 s, 28 from 4 to 8 s, 16 from 8 to 20 s, 2 above 20 s (a 30 s shot at 187 s and a 41 s shot at 625 s).
- Caution: the count is inflated. Phone footage of a monitor flickers (screen refresh and auto exposure), and meme flashes, whip-pans and day-pill transitions also trip the 0.3 threshold. The true count of intentional cuts is lower. The feel of the edit is "something changes about every 2 to 3 s", not 300 separate shots.
- By section (cuts per segment, average shot): intro 0 to 80 s, 45 cuts, 1.7 s; built and background 80 to 165 s, 24 cuts, 3.4 s; days 165 to 545 s, 170 cuts, 2.2 s; launch and demo 545 to 601 s, 21 cuts, 2.6 s; cost 601 to 696 s, 15 cuts, 5.9 s; outro 696 to 734 s, 24 cuts, 1.5 s.
- Shape: fastest at the open (flash montage), steady about 2 s through the day sections, slowest in the cost analysis (screen recordings held long so numbers can be read), fast again on the outro. The cost section is the only one that slows down for reading.

## Caption style
- There are no continuous subtitles and no word-by-word captions. All on-screen text is chosen, short and tied to a beat.
- Title card (0 to 3 s): white, heavy condensed geometric sans, ALL CAPS, left-aligned in the left half, tight leading, blur-in line by line, footage texture inside the letters.
- Typed text cards (about 38 s, 45 s, 535 s): full black frame, white bold sans (clean grotesque), sentence case, left-aligned, about 2 lines, typewriter reveal with a visible blinking caret, the last line often ends with straight quote marks for a "quote" feel. Used for the claim he disputes and for the lesson. Pauses VO slightly (about 1 s) to let it be read.
- "Day N" label: white rounded-rectangle pill, black bold rounded-sans, lowercase "day 4", with a soft drop shadow, placed upper-centre or upper-left of the shot. Same object every time, only the entry changes (slit wipe on day 2 and 9, whip-pan on day 4, grid card on day 5, simple fade on days 3, 8 and 10).
- Preview labels (50 to 75 s): handwritten marker "Days N" in white with a faint glow, lower-left over footage; "Launch Day" in handwriting on a white pill.
- Section heading cards ("TECH STACK:", "COST ANALYSIS:"): chunky stencil-pixel display type, white, caps, on a charcoal graph-paper grid, top-left. Types in letter by letter.
- Emphasis is by object, not by colour: bigger icon tiles with white labels (white outline, rounded corners), arrows that draw on, blue rectangular highlight boxes on pricing text.
- Frames: `t041_0.jpg` (typed quote), `t158_0.jpg` (TECH STACK card), `t625_0.jpg` (COST ANALYSIS).

## Motion graphics
- Everything is small and flat. Rounded dark pill containers with white outline, logo tiles with a one-word label, arrows with a "wipe to reveal" draw-on. They pop in with a small overshoot and sit over a blurred, darkened copy of the shot so they read without a hard cut.
- Same-slot text swap: one card ("Serverless Backend") changes one word ("REPO 1", "REPO 2") with no re-entry, so the viewer reads "this thing changed" without a new graphic.
- Map-pin path (30 s): a line draws across a blurred feed and pins drop on it, a stand-in for "the roadmap" in the VO. A cheap and effective "journey" visual.
- Zoom-blur whip into the first scene; blur-dim hold on the cost icons (65 to 75 s) as a teaser; fake UI gags (Windows XP popups, VCR overlay with REC counter, "Finding Trolls" queue) used as visual punchlines.
- Subscribe lower-third: avatar, like, red button, bell animate through "clicked" states, over live footage.
- Frames: `t218_0.jpg` (slit-wipe day 2).

## Sound, music, silence
This is from audio analysis (ffmpeg loudness, silence detection, spectrograms) plus the transcript. I did not listen by ear.
- Voice-over only, one speaker, no on-camera presenter. Integrated loudness -23.1 LUFS, loudness range 3.5 LU, true peak -5.8 dBFS. 5-second RMS stays between about -25 and -27 dBFS for almost the whole video (steady, heavily levelled voice). Quieter patch about 515 to 535 s (down to -30 dBFS) and a fade-out in the last 8 s.
- No music bed detected: 18 gaps of 0.25 s or longer fall below -50 dBFS, so the background goes fully quiet between phrases. There is no sustained tonal layer in the spectrogram.
- Meme clips carry their own audio and are timed to a spoken word. Several short "words" in the transcript ("Nice.", "Thank you very much.", "I got you") are the meme audio, not the narrator, and they land at 236, 302, 377 and 565 s. They are 1 to 2 s long, hard in, hard out.
- 573 to 601 s (the reveal): no speech for about 19 s. The spectrogram shows a repeating click/tick at about 2 to 3 per second and silence between, so it reads like UI or typing sound design. A silent-ish reveal gives the product the stage.
- Pauses are short (0.4 to 0.7 s) and sit at topic turns. No dramatic silences.

## Framing and camera
- Main footage: a handheld camera (it looks like a phone; 50 fps, 16:9) pointed at one curved ultrawide monitor on a desk with RGB ambient light (orange left, purple and blue right), peg-board wall. The camera sways a few degrees, moves in and out, sometimes pans along the screen. It is a real, imperfect, owned-location shot, not a screen recording. Monitor glare and moire flicker are visible and not hidden.
- Screen recordings are cut in only when the viewer needs to read text: the app, the n8n workflow, the AWS pricing pages, the ChatGPT cost answer (with blue highlight boxes).
- Frames are always 16:9 with 1920x1080 delivery. Day 2 and 9 use pillarboxed phone shots with black bars as a transitional device.
- No face, no hands, no talking head. A cartoon avatar (glasses and hoodie) is the on-screen "person" in the promise, the avatar bubble and the subscribe overlay. Works because the video carries a personality through VO phrasing and memes.

## Ending and CTA
- Payoff first (cost number at 601 to 696 s), then a short, polite CTA from 696 s: try the site (domain said twice), leave feature feedback, like, other projects, subscribe, "see you in the next video".
- The subscribe overlay animates over the app demo. It is a lower-third, not an end card. There is no outro music and no "next video" card. The last frame is black at about 733 s. The first-frame and last-frame are both black, which makes the loop feel finished.
- Retention devices in the body: the day pills and chapters (each day is a mini-episode), the promised cost number ("promised at the beginning"; teased at 65 to 75 s and 150 s), and the "stay till the end" line at about 165 s.

## Steal for ZAB (our footage: daily founder countdown series, real phone footage, comedy of nerves)
1. **A day pill that never changes.** One white rounded "day N" pill, lowercase, bold, upper-left, 1 s on screen, first frame of each daily post. Vary only the entry (slit wipe, whip-pan, fade) across the week so a series feels designed. For ZAB: "day 7" on the founder's phone shot, with a countdown "days left" pill in the same style for the countdown version. Cost: one reusable template.
2. **Open with the whole arc in 3 s.** Claim first, then a 3 s flash of every pill (day 1, 4, 8, 10) in six cuts. For a ZAB episode: say the result and the number in the first sentence, then flash the previous days' phone shots with their day pills before the first story beat. Black first frame, no logo.
3. **Real phone footage as the main texture, screen recording only where the text must be read.** Shoot the monitor or the product on the phone, handheld, with a few degrees of sway; do not hide glare. For ZAB's real phone footage this is the house look: let one cut be a slightly shaky phone shot of the real dashboard, then cut to a screen recording only for a number. Blur and darken the phone shot behind any card.
4. **Comedy of nerves = a running gag plus a meme sting on one word.** He repeats one line ("glad I didn't start my startup yesterday") on days 2, 7 and 8, and each failure ("everything broke again", "fake testing") gets a 1 to 2 s hard-cut meme with its own audio on the exact word. For ZAB: pick one recurring nervous line per series, add one 1 to 2 s reaction clip per day on the beat of the failure, hard in and out, no fade. Use cleared or self-made reaction clips only, never lifted ones. Frame `t302_5.jpg` shows the full-frame form.
5. **Typed truth cards as chapter breaks.** A full-black card, white bold sans, left-aligned, typewriter with a blinking caret, one sentence of "what I learned" or the claim being argued ("I had an idea ... used AI"). About 3 to 4 s each, once per 3 to 4 minutes (or once per daily post). For ZAB: the daily lesson as a typed card after the failure beat.
6. **A teaser for the number, then the payoff.** The cost tiles show up blurred at 65 to 75 s and 150 s, and pay off at 601 s with a highlight box on each real figure. For ZAB: tease the day's real number (spend, signups, revenue) in the first 10 s as a blurred card, then show it as a clear tile with a highlight box at the end. Numbers must be real.
7. **Same-slot text swap for "what changed today".** One small card, one word changes, no re-entry ("REPO 1" to "REPO 2"). For ZAB: a single "status" pill that updates through the day's footage.
8. **A wordless reveal.** 19 s with no talking: just click/tick sounds and the finished thing on screen. Use when the product is shown for the first time.

## What not to copy
- Others' thumbnails, tweets and videos used as b-roll in the first 45 s are commentary on public content. We only use footage we own or have cleared.
- The meme clips are third-party media. Use our own reactions or licensed assets.
- Mis-heard nouns in the local transcript (see Source) are not the creator's words; do not quote the transcript as fact.

## Key frames (tracked, under 200 KB each)
`field-founder/cbcb-saas-10-days-FWkVBjcVw18-frames/`: `t001_5.jpg` (title), `t004_5.jpg` (day-1 flash), `t041_0.jpg` (typed quote), `t158_0.jpg` (tech stack), `t218_0.jpg` (day-2 slit wipe), `t302_5.jpg` (full-frame meme sting), `t625_0.jpg` (cost analysis), `t716_0.jpg` (subscribe overlay).
