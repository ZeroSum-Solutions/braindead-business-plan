# Adam Stewart, "Can Claude Code make a bricked old Android TV feel brand new?"

Study only. Local copy lives in `../media/7701363207578897671.mp4` (git-ignored). Do not republish. We copy techniques, never content, footage, words or music.

## Source and real metadata (yt-dlp, pulled 2026-11-20)
- URL: https://www.tiktok.com/@adamstewartmarketing/video/7701363207578897671
- Creator: adamstewartmarketing ("Adam Stewart | AI", "Marketing"). Platform: TikTok. Form: short (long for a short).
- Uploaded 2026-10-27. Duration 142 s (142.1 s). Source 576x1024, 23.976 fps, HEVC; audio mp3 44.1 kHz stereo (TikTok "original sound").
- Views 802,400. Likes 63,500 (7.91% like rate). Comments 1,930. Reposts 2,718.
- Outlier: 164.6x his median views (median 4,875.5 views on the profile pull). Picked over his 1.7M video, which has a 0.07% like rate (likely paid).
- Caption text (his own): "Claude found my TCL on the Wi-Fi, deleted 30 apps TCL won't let you uninstall, fixed a Google sign-in stuck in 2018 and built an Apple TV style home screen that opens the moment I turn it on. Part 2 of hacking my TVs with Claude Code (Part 1 was my Samsung)." Series framing in the post copy.
- Transcript: none. TikTok has no captions track and the watch script (`--no-whisper`) returned "none available". Spoken words below come from the burned-in word captions I read in frames, so they are a good proxy but I did not hear the audio and some words between sampled frames are missing. Where I paraphrase, I say so.
- Method: yt-dlp, `measure cuts` (HyperFrames CLI 0.9.72, saved at `../measure/7701363207578897671.cuts.json`), `measure frames --range` plus ffmpeg tile sheets (hook at 5 fps, 3 s overview, one frame per shot, end and counter strips), ffmpeg volumedetect, ebur128 and silencedetect.

## Hook, first 3 s
- Words (from captions, one word at a time, about 0.2 s each): "can / use / Claude / to / hack / my / old / Android / TV / and / make / it feel brand new / again?" The question is finished at 4.3 s, so the full hook is one 4.3 s spoken sentence. Poster frame is the word "hack" at 1.1 s.
- Visual: full-frame, handheld-looking to-camera shot, a man in a grey cap, clear glasses and black tee, in a warm dim room. He holds a TV remote toward the lens and gestures with both hands. Warm orange background practicals, shallow depth of field, slight wide-angle lens distortion. Caption sits at about 59% of frame height (chest level), not at the bottom.
- Read: the hook is a plain, specific question with a nerve in it (a person about to hack his own TV). No logo, no intro, no "hey guys". The remote in his hand is a prop that already tells you the subject before the words land.
- Immediately after (4.38 s): hard cut to a handheld POV of the dead TV on the wall with the remote in frame. Pill label "My old TCL" fades in at about 4.8 s. This is the "see the problem" proof 4 s in.

## Structure, beat by beat (shot boundaries from measure cuts; layouts read from frames)
Layout key: FULL = one source fills 9:16. SPLIT = stacked 50/50, an insert (screen recording or phone shot of the TV) in the top half as a rounded card on near-black, his second-camera face in the bottom half, the word caption sitting on the seam.

| t (s) | Layout | Beat |
|---|---|---|
| 0.0 - 4.4 | FULL face | Hook question, remote in hand. |
| 4.4 - 7.5 | FULL phone POV | The dead TCL on the wall, "My old TCL", then a push in to "No channels, please press OK key and scan!". "this is my ... bricked". |
| 7.5 - 11.2 | SPLIT | TV settings menu with a "TV space is full..." dialog, label "TV space is full...". "literally ..." |
| 11.2 - 13.9 | FULL face | "fix this" (the ask). Closer, wider-eyed. |
| 13.9 - 28.4 | SPLIT | Longest hold (14.5 s). Empty "New session" Claude chat box on cream, prompt typing in live ("I want to remove all the bloatware and create a clean apple tv style menu with all apps deleted and started fresh with my TCL"). He narrates "I'm just gonna type ...". The typed text is the scene's motion. |
| 28.4 - 30.8 | SPLIT | Chat shows Claude's clarifying questions. Then TV shot "Factory reset: wiping..." |
| 30.8 - 37.5 | SPLIT | Custom motion graphic on dark: "Claude: 'Try 1234'", four empty boxes and a keypad, digits 1-2-3-4 fill and keypad keys highlight in orange. It replaces footage that did not exist (a PIN is not filmable). |
| 37.5 - 41.9 | SPLIT | Chat answer with a salmon highlighter on the key sentence. |
| 41.9 - 53.3 | SPLIT | Phone footage of TV Settings > About, label "Settings > About", then "On Build: press Enter 7 times", then "Enter x4". He narrates the developer-mode trick; the label and a visible remote press do the teaching. |
| 53.3 - 62.7 | SPLIT | Chat ("I found the TV on your network myself at 192.168...") then TV "Allow USB debugging?" pop-up. Claude does the work, he only clicks Allow. |
| 62.7 - 71.2 | SPLIT | Chat and TV pop-up repeat as the retry loop ("it popped up but I clicked away too again"). Small comic beat: he missed the prompt. |
| 71.2 - 81.7 | SPLIT | Counter card on dark: "Reading every app on the TV" with a big bold "30" that counts up. |
| 81.7 - 87.7 | SPLIT | Counter lands on "111" with sub-line "apps, fresh out of a factory reset". Then chat showing Claude sorted apps into groups. |
| 87.7 - 93.1 | SPLIT | A 0.2 s flash shot at 87.67-87.88 (two cuts back to back), then chat with salmon highlights on "Removed all 30 bloat apps". |
| 93.1 - 102.4 | SPLIT | Result line: "from 111 apps to 81". Then the Google sign-in screen on the TV, label "Google sign-in", error "Something went wrong". First failure beat, he leans back and laughs. |
| 102.4 - 110.2 | SPLIT | Chat: Claude finds the root cause (Google Play services and WebView stuck on 2017-2018 versions). Table "Before / Now" with salmon highlights. |
| 110.2 - 113.5 | SPLIT | "Signed in: Google Play works" then a tilted-camera TV home screen. Win beat. |
| 113.5 - 120.4 | SPLIT | "Claude building the home screen", "One row. Big icons.", "No ads. Super clean." Four labelled TV shots in about 7 s, one per phrase. |
| 120.4 - 128.3 | SPLIT | Second problem: TV boots to Live TV. Terminal card "adb logcat | boot" with a lower-third "TCL forces Live TV on every startup", then chat with the fix. |
| 128.3 - 131.7 | SPLIT | Chat confirms. He braces. |
| 131.7 - 137.3 | SPLIT | "Moment of truth": black TV, he says "turn it on". Then home screen, label "Straight to my apps". |
| 137.3 - 142.1 | SPLIT | He pumps a fist ("yes"). End card on dark: "The exact prompts I used / Comment TV (pill) / and I'll send it across". Last 1.15 s silent. |

Comedy-of-nerves read: the three jokes are all small failures he shows (the prompt he clicked away, the "Something went wrong" error, the TV that still boots to Live TV). Each is set up, shown on the TV, then solved by Claude in one chat reply. He never explains the tech beyond one phrase.

## Cut data (HyperFrames `measure cuts`)
- Detected cuts: 30 hard cuts, so 31 shots in 142.1 s. HyperFrames also flagged two non-cuts that I did not count: a fast move at 24.4 s and a flash at 44.3 s (screen content changing inside a shot).
- Average shot 4.58 s. Median shot 3.38 s. Longest hold 14.51 s (13.9 to 28.4 s, the live prompt typing). Shortest 0.21 s (87.67 to 87.88 s, a flash).
- Shots under 3 s: 12. Between 3 and 6 s: 12. Over 6 s: 7 (14.5, 11.4, 10.5, 9.3, 8.5, 7.8, 6.7 s; the exact list is in the JSON).
- Cut times (s): 4.38, 7.55, 11.22, 13.89, 28.40, 30.82, 37.54, 41.92, 53.35, 56.60, 60.31, 62.73, 71.20, 81.71, 85.67, 87.67, 87.88, 90.59, 93.09, 102.39, 110.19, 111.90, 113.53, 115.70, 117.95, 120.37, 125.13, 128.34, 131.72, 137.26.
- What the cuts mean here: after 13.9 s the face never leaves the bottom half. The picture does not "cut" away from the speaker; the top-half insert swaps. So the real rhythm is one insert change every 2 to 5 s over one continuous voice. The pace tightens at the payoff: from 110 s to 128 s the cuts come every 1.6 to 2.4 s with a different TV state each time.
- Audio is continuous: no pause longer than 0.35 s below -35 dBFS except the last 1.15 s. The voice track has been gap-trimmed (a "tight" cut) even though the picture is split-screen.

## Caption style
- Word-by-word, one word on screen at a time (about 5 words per second in the hook, 2 to 3 per second later). Words swap with a hard cut, no animation I could see.
- White, bold geometric sans (looks like a Space Grotesk or Sora-type face), lowercase except proper nouns and "TV"/"Claude"; trailing punctuation kept only for questions ("again?"). No outline, a very soft drop shadow, no colour accent. Size about 4% of frame height.
- Position: horizontal centre, about 50 to 59% of frame height. In FULL layout it sits on his chest. In SPLIT it sits exactly on the seam between insert and face, so the eye reads insert, word, face as one column.
- Emphasis comes from the insert pill labels, not from the caption colour (below).
- Insert labels: small white sans on a dark translucent rounded pill, bottom-left corner of the insert card ("Factory reset: wiping...", "Settings > About", "On Build: press Enter 7 times", "Allow USB debugging?", "Google sign-in", "Something went wrong", "No ads. Super clean.", "Moment of truth"). Quoted UI text uses curly quotes. A label changes every beat and states what the viewer is looking at.
- Screen-recording emphasis: salmon highlighter boxes over the single key phrase in Claude's reply ("Removed all 30 bloat apps", "from 111 apps to 81"). One highlight per screen.

## Motion graphics
- Count-up number card: dark card, small grey line "Reading every app on the TV", number in heavy white sans ("30" then "111"), sub-line "apps, fresh out of a factory reset". The number is the whole frame.
- Typed-keypad card: "Claude: 'Try 1234'", four boxes fill, keypad keys light salmon. It makes a spoken detail visible without footage.
- Rounded-corner inserts on near-black, with the card edges visible, so the stack reads like a phone app, not a video.
- Terminal card with a lower-third bar ("TCL forces Live TV on every startup") laid over dim log lines.
- End card: three type sizes (small grey lead-in, big white "Comment", grey pill "TV", small sub-line) revealed in order over his face.
- Nothing flashy: no zoom-punches, no shake, no emoji, no sticker graphics. All motion is the screen content itself plus label fades.

## Sound, music, silence
- Voice only as far as I could verify. Loudness is about -15 LUFS integrated, loudness range 3.5 LU, true peak -0.8 dBFS (a loud, even, platform-ready mix). Mean level -19 dB.
- I could not confirm whether a quiet music bed sits under the voice (the noise floor never drops under -35 dBFS). The creator tag says "original sound", so treat music as unproven.
- Silence: only the last 1.15 s (140.96 to 142.1 s), after the CTA line. No mid-video silence beats. The pause for comedy is carried by a visual (his face, the black TV at "moment of truth") rather than by silence.

## Framing and camera
- Two angles of the same man: A = tight, centred, wide lens, eye-level, looking into the lens (hook and "fix this"); B = a second camera from his right, three-quarter profile looking off to a laptop, shown in the bottom half of every split. The glance at the laptop is what sells "I am working with Claude" even though the footage shows no keyboard.
- The TV shots are handheld phone clips: tilted, close, with the remote entering the frame. They look like the real thing, not screen grabs.
- Warm practical lighting and cap and tee give a consistent look across the whole 142 s. His eyeline is the only variation.
- 9:16 everywhere, source 576x1024 (the TikTok-compressed file). No letterbox.

## Ending / CTA
- Win beat: "Moment of truth", black TV, home screen appears, label "Straight to my apps", he pumps a fist ("yes").
- CTA: the lead magnet. Card text "The exact prompts I used / Comment TV / and I'll send it across", read aloud as the card shows. The keyword is the same word as the video's subject, so the comment is easy and on-topic. The 63.5K likes and 1.9K comments are consistent with a comment-to-DM funnel (inferred, not verified).
- No loop back to the hook, no logo. Last 1.15 s is silent video of the card.

## Why it worked (my read)
1. Specific, funny, visible stakes in one sentence at 0 s.
2. Every claim has a picture within 3 s: the TV, the chat reply, the number, the label.
3. The split screen means the viewer never loses the person, so a 142 s story still feels like a conversation with one friend.
4. Real failures (clicked away, sign-in error, still boots to Live TV) keep the middle from feeling like a tutorial.
5. A word-keyword CTA with a clear reward.

## Steal for ZAB (techniques, not content; applied to Devin's footage)
1. **Hook as a question with a prop.** Day video opens with Devin holding the actual object of the day (the phone he is about to cold-call from, a laptop open on the agent run) and one question of 7 words or fewer ("Will an agent get me a sale today?"). First caption word by 0.2 s, no intro. Fits our voice rules (sentence case, no emoji, short hook).
2. **50/50 split with the caption on the seam.** Top half: screen recording or phone shot of what the agents are doing (CRM, call log, Slack, the dashboard). Bottom half: Devin's second-angle reaction. Caption stays at 50 to 55% height so it never covers the insert or his face. Use for every "agents did X while I watched" beat.
3. **Insert pill labels, one per beat.** Bottom-left white sans pill on dark glass for what the viewer is seeing ("Calling lead 3 of 10", "Voicemail", "Agent sent the email"). Quoted UI text in curly quotes. Replaces long captions for the screen part.
4. **Count-up card for the number that matters.** Use the "N days left" or the sales counter as a full-frame dark card with a big rolling number and a one-line sub-label (exact `Reading every app on the TV` style). One number, one line, held 1 to 2 s.
5. **Draw what cannot be filmed.** The keypad graphic stands in for a PIN. For ZAB: a small 4-box or 3-step card for things like "agent drafted 12 emails, I approved 3", built in HyperFrames, same dark card as the counters so it looks native.
6. **Three small failures, each solved in one reply.** Keep real mistakes (a call that goes to voicemail, a bounced email, the agent misreading a lead) in the cut, then show the fix in one screen insert. That is our comedy-of-nerves engine; do not tidy it out. Claims rules still apply: only show results that happened.
7. **Moment-of-truth beat before the result.** A black or neutral shot (screen off, phone face down) with a 3-word label ("Moment of truth") and a held breath, then the result. Pair with a fist or exhale from Devin. Pay off with the real result only.
8. **Keyword CTA that matches the subject.** End card "Comment <word>" in the same type as the counters. Needs approval for any send to real people (BRIEF.md hard rule), so the card is only ever a request, and the DM or link is a person-approved action.
9. **Trim the gaps but not the face.** Gap-trim the voice (no pause over 0.35 s) and let the picture hold on his face for breath. The silence is only the last second.

## Do not copy
- His content (TCL, Android TV, Claude Code, "hack my TV"), his lines, his cap-and-tee look, his lighting, his exact insert label wording, the "Comment TV" keyword, his song or voice.
- Rules of ours that win: no exclamation marks, no emoji, sentence case, hook of 7 words or fewer visible by 0.5 s, small corner day label that is never the first words (`05-brand/voice.md`), and no claim without evidence (`05-brand/claims.md`).

## Files
- Poster: `../gallery/7701363207578897671.jpg` (576x1024, 25 KB; the word "hack" at 1.1 s).
- Preview: `../gallery/7701363207578897671.preview.mp4` (540x960, h264+aac, 60 s highlight of 81.7 to 141.7 s: the 111 counter, the sign-in fail, root cause, results, moment of truth and CTA; it is the best-edited stretch, with the fastest cuts and all the label types).
- Cut data: `../measure/7701363207578897671.cuts.json`.
