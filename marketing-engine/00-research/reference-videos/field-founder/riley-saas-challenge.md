# Riley Brown - "You can build basically any SaaS app in a few hours" (TikTok)

Study only. Local and private. Techniques are reusable; the content, script, footage and graphics are not.
Rights line: input = third-party TikTok video, source = tiktok.com via yt-dlp, licence = none (study copy, never republished). Key frames below are small stills kept on the local machine only (git-ignored, never committed). The full video is in `../media/` (git-ignored).

## Source and real metadata (yt-dlp `info.json`, fetched 2026-11-19)
| Field | Value |
|---|---|
| URL | https://www.tiktok.com/@rileybrown.ai/video/7690318295072787743 |
| Creator | Riley Brown (@rileybrown.ai) |
| Uploaded | 2026-09-27 |
| Duration | 129 s (2:09) |
| Views / likes / comments / reposts | 392,100 / 28,000 / 415 / 1,639 |
| Like rate | 7.1 % of views (28,000 / 392,100) |
| Sound | "original sound - Riley Brown" (own voice, no licensed track) |
| Best file TikTok offered | 576x1024, h265, 30 fps, 165 kbps video (540p; no 1080p exists for this post) |
| Creator median views (last 40 TikToks) | 42,400, taken from the brief, not re-checked here (about 9x) |
| Caption (post text) | "You can build basically any Saas app in a few hours. If you don't believe me, try it. - Open Claude Desktop (Claude Code) - Use Opus 5.5 - And tell Claude the exact features you use in all of your apps - Tell it to build an app that has all those features" |

Transcript: TikTok auto-captions (`eng-US` vtt, 476 words, 3.7 words per second). No Whisper. Burned-in captions are separate from these and read from frames.

Tools: yt-dlp, ffmpeg scene detection (`select='gt(scene,T)',showinfo`), `silencedetect`, `ebur128`, contact sheet plus individual frames read by eye.

## Layout (the main idea)
9:16 frame split about 60/40:
- Top 60 %: proof layer. Screen recordings and hand-drawn whiteboard graphics.
- Seam at about y = 60 %: the captions sit exactly on the join.
- Bottom 40 %: talking head, chest-up, never changes.

Bottom half is one locked, continuous take. Scene detection on the bottom crop at threshold 0.1 returned zero events: no jump cuts, no punch-ins, no zooms. The only thing that changes is the top half.

## Hook, 0-3 s
- Words: "Opus 5.5 is so unbelievably good that people are starting to say..." The claim is the hook. The "if you don't believe me, try it" challenge is NOT in the first 3 s. It lives in the post text and is spoken at 2:03 ("Just try it").
- Visual 0-2.9 s: dark whiteboard, big coral starburst logo and "Opus 5.5" in white handwriting font, mouse cursor visible. Top panel is full width. Below, Riley talks with both hands up and wide eyes (high energy, direct eye contact).
- Caption: "Opus 5.5 is so" with the active word in orange. Active word moves each ~0.5 s.
- 2.9 s: the top panel switches (scale-down, black bar appears at top) to a tweet embed (115.4K views, "you can genuinely build most saas apps in a few hours") under a coral heading "Every Tool you use can be vibe coded". That is third-party social proof inside 3 s.
- No cold open, no logo sting, no title card. Speech starts at 0.02 s.

## Structure beat by beat (times from the vtt and scene events)
| Time | Spoken | Top panel |
|---|---|---|
| 0:00-0:03 | Claim: Opus 5.5 is unbelievably good | Opus 5.5 title on whiteboard |
| 0:03-0:08 | People say you can build most SaaS in hours | Tweet embed, 115.4K views |
| 0:08-0:09 | "And you know what? This is actually true." | Camera pans to a row of tool logos |
| 0:09-0:14 | "I've cancelled four subscriptions in 24 hours" | Logos (Notion, Drive, Typefully, one more) crossed out with red marker, 7.7 s |
| 0:14-0:30 | Notion is bloated; every tool has many features, you use few | Pie charts "Features" vs "Features you use" (blue and yellow), 16.1 s and 24.3 s |
| 0:30-0:46 | The one Notion feature he keeps: comment on script, paste a video | Real Notion screen recording, comment box, cursor, 40.1 s |
| 0:47-0:57 | 7 seats, $20 each, AI add-ons he does not want | Text card "7 people on my team / 20 / seat / month", small blue sub-notes |
| 0:57-1:06 | "Three days ago I decided to try" | Whiteboard of pies and lines per tool, then Claude Code prompt typed live (64.5 s): "Please build a replacement app for notion, typefully, drive, and mymind..." |
| 1:06-1:09 | "4 hours later I had this app" | HARD CUT at 66.2 s to the finished app (Scripts list) |
| 1:09-1:23 | Comment, paste an asset, "include this in the intro", share link | App screen recording, cursor, paste menu, share dialog (74.9, 77.0, 81.9 s) |
| 1:23-1:28 | "Every link is shareable" | Hard cut 85.5 s to a fresh browser (proof link works), 86.2 s back |
| 1:28-1:37 | mymind clone, Twitter scheduler | mymind-style board (88.3 s), post composer (90-97 s) |
| 1:37-1:45 | Library of assets | Asset grid (97.6 s) |
| 1:45-1:53 | "Done with Opus 5.5 Medium, nowhere near my limits, $20 of credits, cancelled four subs" | Claude Code effort slider "Medium" + usage panel (102.0 s) |
| 1:54-2:01 | "My stack: Claude Code, Vercel, Convex" | Three logos with tiny labels "Claude Code / host / Convex" (113.2 s) |
| 2:01-2:03 | "I promise you this is actually possible" | Cartoon "The Anti AI Developer" with four red objections (121.5 s) |
| 2:03-2:09 | "Just try it. Don't listen to the naysayers... you can genuinely build most SaaS apps in a few hours." | Camera swings back to the opening tweet, last frame holds on it |

Shape: claim, proof, pain (cost), "I tried" turn, result demo, receipts (cost + stack), straw-man objections, dare. The ending repeats the opening line almost word for word.

## Shot count and rhythm
- Bottom talking head: 1 continuous shot, 0 cuts.
- Top panel, scene>0.1 clustered at 0.5 s: 20 changes, so 21 segments, average 6.1 s. At the lower 0.05 threshold: 32 changes, so about 33 segments, average 3.9 s.
- True hard cuts (full-frame scene>0.3): 5, at 66.2, 85.5, 86.2, 90.1, 102.0 s. Everything else is an animated pan, zoom or pop on one canvas.
- Longest stretch with no top-panel change: 22.2 s (40.1 to 62.3 s, the Notion pain-point block).
- Top-panel change every 5-10 s in the first minute (2.9, 7.7, 16.1, 24.3, 30.0, 40.1 s), then much faster in the demo block (74.9, 75.5, 77.0, 81.9, 85.5, 86.2, 88.3, 89.2 s).
- Pauses: only 4 pauses longer than 0.3 s below -35 dB in 129 s (72.1, 77.5, 78.8, 101.8 s). The longest is 0.70 s. Dead air is cut hard.

## Caption style (burned in, separate from TikTok auto-subs)
- Font: bold geometric sans (reads as Montserrat/Poppins weight), sentence case, no all-caps.
- Colour: white, with the currently spoken word in orange. The orange matches the Claude starburst.
- Position: centred on the seam between the two halves, about 60 % down the frame. Never over the face.
- Size: large, about 4-5 % of frame height.
- Chunking: 2-3 words per chunk, replaced every ~0.5-1 s, word-by-word highlight (one word lit at a time).
- No box, no outline, soft shadow only. Captions never cover the talking head.
- Emphasis words are not styled separately; the moving highlight does the emphasis.

## Motion graphics
- One dark Excalidraw-style whiteboard used as an infinite canvas. A virtual camera pans and zooms across it. That is why scene detection finds so few cuts.
- Hand-drawn handwriting font: coral headings, white labels.
- Red marker strikethroughs over tool logos.
- Duplicated pie charts as a visual metaphor (small yellow slice = features used).
- Embedded tweet screenshot with view count as a prop.
- One cartoon stock figure with red objections ("Yeah well it's not secure / not scalable...").
- Live cursor visible in every screen capture; cursor movement is the pacing device.
- Screen recording scale changes: it fills the top panel, then shrinks and leaves a black bar at the top (3.0 s, 85-113 s). Not a clean fixed letterbox.

## Sound
- Voice only. Integrated loudness -18.9 LUFS, loudness range 3.0 LU: very even, compressed.
- Noise floor in pauses is -53 dB RMS with peaks at -38 dB. That is room tone, not a music bed. By level there is no music. I did not hear the audio; SFX presence is not verified.
- Pace 3.7 words per second. Silence is used as punctuation only twice (0.7 s at 77.5 s, the "However," beat at 0:46).
- Tone: confident, a little amused, energetic hand gestures in the first 10 s, then calmer and mostly looking down at the screen.

## Framing and camera
- Talking head: fixed tripod, chest-up, eye level, centred, shallow depth of field. Shotgun mic in the lower third (visible), warm shelf and monitor background, posters. Looks to camera in the hook and ending, looks down at the screen during demos.
- Top half is flat screen capture. No handheld, no camera motion in the real footage.

## Ending and CTA
- Spoken: "I promise you this is actually possible. Just try it. Don't listen to the naysayers because you can genuinely build most SaaS apps in a few hours."
- It is a dare, not an ask. No "follow", no "link in bio", no end card, no outro music.
- The instructions list sits in the post text (4 bullets), so the video stays clean.
- Last frame is the opening tweet. First and last lines match, which suits looping.

## Key frames (small, in `frames/`)
| File | What it shows |
|---|---|
| `frames/riley-saas-challenge_000_0s.jpg` | Hook: Opus 5.5 title card, caption on seam |
| `frames/riley-saas-challenge_003_0s.jpg` | Tweet proof embed at 3 s |
| `frames/riley-saas-challenge_024_3s.jpg` | Pie-chart metaphor |
| `frames/riley-saas-challenge_064_5s.jpg` | Prompt typed live at the "I decided to try" turn |
| `frames/riley-saas-challenge_066_5s.jpg` | After the hard cut: finished app |
| `frames/riley-saas-challenge_077_5s.jpg` | Demo with visible cursor |
| `frames/riley-saas-challenge_121_7s.jpg` | Straw-man "Anti AI Developer" |
| `frames/riley-saas-challenge_128_5s.jpg` | Final frame, back on the tweet |

## Steal for ZAB (technique only, mapped to our footage)
1. **Split-screen 60/40 with the captions on the seam.** Bottom 40 %: the founder's real phone footage, one locked take. Top 60 %: the proof layer (agent dashboard, canvas, the day's countdown number). Captions sit on the join so they never cover the face. Spec for the Video Editor: seam at 60 % height, caption baseline just above it.
2. **Word-by-word highlight caption spec for the Motion Designer.** 2-3 word chunks, bold sans, sentence case, white with one accent colour on the active word, soft shadow, no box. Use the ZAB brand accent, not orange. Caption timing from word timestamps, one chunk per 0.5-1 s.
3. **One persistent canvas plus a virtual camera instead of cuts.** Build the "Day N" board once (countdown number, agent task list, our result) and pan/zoom over it. Save the hard cut (5 in 129 s here) for a single "reveal" beat: our version of "4 hours later I had this app" (agent output appears). Keep the camera on the same canvas for the whole daily series so each episode feels like the same room.
4. **Put the real action on screen at the decision moment.** Riley types the actual prompt as he says "I decided to try" (64.5 s). For ZAB, show the real task or message being sent to the agent as the founder says it, with the actual timestamp.
5. **Tight edit with one held beat.** Pauses over 0.3 s are rare here (4 in 129 s, max 0.7 s). For comedy of nerves, trim pauses to 0.3 s everywhere except one chosen held beat of 0.6-0.7 s after the line that scared the founder. The held beat becomes the joke.
6. **Straw-man caricature before the ask.** At 2:01 Riley draws the "Anti AI Developer" and lists the objections in red handwriting, then answers with "just try it". For ZAB the nervous-founder version: a cartoon of the inner critic (or a real naysayer line) lists four objections, then the founder says one calm line. This turns doubt into the funny moment.
7. **Bookend the first and last line, and keep the CTA out of the video.** The ending repeats the opening claim almost verbatim and the last frame returns to the first graphic, so the loop is clean. Put steps or links in the post text. Spec: write the closing line as an echo of the hook; end on the opening graphic.

Not worth copying: the 5-9 s average top-panel hold is fine for a screen demo, but our footage is phone video, so aim for a visual change every 3-5 s on the top layer, as in the demo block.
