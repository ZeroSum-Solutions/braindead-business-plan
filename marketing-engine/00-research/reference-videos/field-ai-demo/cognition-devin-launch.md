# Cognition: "Introducing Devin, the first AI software engineer" (editing breakdown)

Local study only. Private. Never republish, re-upload or send the media. The file sits in `../media/fjHtjT7GO1c.mp4` (git-ignored). We copy techniques, not content.

## Source and real metadata

All numbers come from `yt-dlp` metadata (`fjHtjT7GO1c.info.json`, pulled 2026-11-19).

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=fjHtjT7GO1c |
| Channel | Cognition (30,800 followers at pull time) |
| Uploaded | 2024-03-12 |
| Views | 1,234,507 |
| Likes | 12,950 (1.05% of views) |
| Comments | 2,200 |
| Length | 109.47 s (1:49) |
| File | 1920x1080, AV1, 23.976 fps, Opus stereo |
| Channel median views | 1,050 (supplied in the task brief, not re-checked here). 1,234,507 / 1,050 = about 1,176x |

Bucket: `field-ai-demo`. Slug: `cognition-devin-launch`.

## Method and limits

- Download: yt-dlp, best at or under 1080p.
- Transcript: YouTube returned HTTP 429 on the caption files (both `en` and `en-orig`, several retries). The watch script (`--no-whisper`) therefore had no captions. The transcript below is the **burned-in caption text read off the frames**. The video has hard-coded captions, so it is the real spoken text. Timestamps are accurate to about +/- 1 s (frames read every 2 s, plus scene-score events for exact cut points).
- Scene detection: `select='gt(scene,0.3)'` found **0 cuts**. The whole video is one continuous screen recording with soft transitions. At lower thresholds: 0.15 finds 1 event (64.2 s), 0.1 finds 4 (27.7, 58.7, 64.2, 84.7), 0.03 finds 20 (merged within 1 s), 0.02 finds 26.
- Frame tooling note: `-ss` seek and the `fps=1/5` + `tile` filter gave wrong or inconsistent frames on this AV1 file. I used `select=eq(n,...)` frame indexes instead. If a future breakdown looks off, check frames by index.
- Audio: I cannot listen. Audio facts below are measured (loudness, silence gaps), not heard. Music is not confirmed.
- Key frames (8, each under 200 KB) are in `cognition-devin-launch-frames/`.

## Hook, first 3 seconds

Weak by short-form standards. It works here on topic novelty, not on the edit.

| Time | Visual | Words |
|---|---|---|
| 0.0 s | Pure black | none |
| 0.5-2.5 s | The **finished state** of the demo: Devin's workspace with the "deployed new app successfully" terminal output and a "Following / Live" bar. It starts punched in and dim, then shrinks and fades to black. Bottom note: "Devin is in private beta and may make mistakes." | none |
| 2.6-3 s | Fade up to a locked wide shot of the CEO on a sofa | caption: "Hey, I'm Scott from Cognition AI" (first spoken line, about 3.0 s) |

The cold open is a 2.5 s wordless spoiler of the end state. There is no hook line, no number, no question. A cold-open flash of the outcome is the one reusable idea. Frame: `cognition-devin-launch-frames/t001_cold-open-end-state.jpg`.

## Transcript (burned-in captions, 25 phrases)

Hey, I'm Scott from Cognition AI / and today I'm really excited to introduce you to Devin / The first AI software engineer / Let me show you an example of Devin in action / I'm gonna ask Devin to benchmark the performance of Llama / on a couple of different API providers / from now on Devin is in the driver's seat / First, Devin makes a step by step plan of how to tackle the problem / After that, it builds a whole project / using all the same tools that a human software engineer would use / Devin has its own command line / Its own code editor / In this case, Devin decides to use the browser to pull up API documentation / so that it can read up and learn how to plug into each of these APIs / Here Devin runs into an unexpected error / Devin actually decides to add a debugging print statement / reruns the code with the debugging print statement / and then uses the error in the logs to figure out how to fix the bug / Finally, Devin decides to build and deploy a website with full styling as the visualization / You can see the website here / All of this is possible today because of the advancements that we've made in both reasoning and long term planning / It's a really hard problem and we've only just started / but we're super excited about the progress that we've made so far / In the meantime, if you'd like to try out Devin on your own real world tasks / send us a request below and we'd be happy to forward it to Devin

About 175 spoken words over about 100 s, so roughly 1.7 words per second. That is slow and calm.

## Structure, beat by beat

| Time (s) | Beat | What the edit does |
|---|---|---|
| 0-2.6 | Cold open | Black, then the end-state UI shrinking and dimming (see hook). |
| 2.6-6.5 | Talking head intro | Locked wide shot, CEO seated. Lower third: "Scott Wu, CEO / Cognition AI" with "Human Software Engineer" under it. Two captions. |
| 6.5-12 | Brand card | Dark card. Logo mark and "Devin" wordmark appear, then dissolve to the text "First AI software engineer" (reads as a typed or revealed line). Caption "Let me show you an example of Devin in action" over it. |
| 12-22 | Setup: the ask | Cut to the screen recording. UI starts empty, then the camera **pushes in about 2x on the prompt box** while the prompt types out. Pull back to the full browser frame at about 21.6 s. A small pill title ("Devin, the first AI software engineer") appears top-centre and stays to the end of the demo. |
| 22-31 | Plan | The Planner tab lifts out of the UI as a centred card. UI behind dims. Caption "First, Devin makes a step by step plan...". |
| 31-43 | Tools tour | Each tool takes its turn as a centred pop-up card: shell (about 31.7 s), code editor (about 36-40 s). Captions name the tool as it appears ("Devin has its own command line" / "Its own code editor"). |
| 43-56 | Research | Browser pop-up with a URL bar and a docs page, then a second docs page. Caption: "decides to use the browser to pull up API documentation". |
| 56-64 | The error | Back to full UI. Error log pop-up at about 58.7 s. Caption: "Here Devin runs into an unexpected error". This is the drama beat at about 55% of runtime. |
| 64-73 | The fix | **Hard cut** at 64.2 s (the highest scene score, 0.20) to an expanded editor with green and red diff highlights. Captions walk the debug loop: add a print statement, rerun, read the logs. |
| 73-78 | Silent hold on logs | About 2.5 s with no audio (71.7-74.2 s) while the log scrolls. A breathing beat. |
| 78-84 | Payoff | "Finally, Devin decides to build and deploy a website". Cut to the finished chart website punched up to fill the frame, caption "You can see the website here". |
| 84.5-87 | Return to human | Cross-dissolve back to the CEO: "All of this is possible today because of the advancements..." |
| 87-95 | Proof chart | Full-frame animated bar chart (SWE-bench). Bars grow, hero bar green, others blue. Caption "It's a really hard problem and we've only just started". |
| 95-103 | CTA | Back to the CEO. "In the meantime, if you'd like to try out Devin..." then "send us a request below and we'd be happy to forward it to Devin". |
| 104-107 | End card | Logo mark assembles from fragments next to the "Cognition" wordmark. Held. |
| 107-109.5 | Tail | Fade to black. Silent (106.9-109.5 s is below -45 dB). |

Spoken-text-to-picture rule: every caption card matches one visible change on screen (tool popup, error, chart). The video shows the work being done in order, one verb per beat.

## Shot count and rhythm

- Prescribed threshold (scene > 0.3): **0 cuts**, so 1 continuous shot. Not useful on its own.
- Editorial count (scene > 0.03, events merged within 1 s): **20 segments**, **average 5.5 s**. Range 1.2 s (71.9-73.1) to 15.1 s (6.5-21.6, soft-dissolve section) and 14.4 s (95.1-end, CTA plus logo).
- At threshold 0.02: 26 segments, average 4.2 s.
- Segment lengths at 0.03: 2.6, 3.9, 15.1, 4.4, 1.7, 4.0, 11.8, 6.5, 6.8, 1.9, 5.5, 3.7, 4.0, 1.2, 4.9, 3.7, 2.8, 2.6, 8.0, 14.4 s.
- Rhythm: slow and even. The pace comes from zooms and pop-up cards, not from cuts. Only one true hard cut exists (64.2 s). Transitions are dissolves, fades through black, and zooms.

## Caption style

- Burned in, bottom centre, about 6-8% up from the bottom edge.
- White, medium weight sans-serif (Inter-like), sentence case, about 2.5% of frame height (about 27 px at 1080p).
- Sits on a dark, slightly translucent **rounded rectangle**, so it reads over bright pages and dark UI.
- **Phrase level**, not word by word. One clause per card, 5-12 words, each held 2-4 s. A new card replaces the old (no animation I could see beyond a swap).
- No colour emphasis, no keyword highlight, no emoji.
- The lower third (name and title) is left aligned, bold white name over a lighter title line, no box.
- Secondary text: bottom-right small grey disclaimer "Devin is in private beta and may make mistakes." and a small grey footnote line under the chart title.

## Motion graphics

- **Virtual camera on a screen recording:** about 2x punch-in on the prompt box (12-21 s), pull-back to full frame, punch-up to the finished website (82 s).
- **Pop-out panels:** the active tool (planner, shell, editor, browser) is lifted out as a centred window with its own chrome and rounded corners. The rest of the UI dims to about 40-50%. This is the main device that turns a long agent run into readable beats. Frames: `t022_plan-popup.jpg`, `t044_browser-modal.jpg`.
- **Persistent pill title** top-centre (about 21 s to about 84 s), a constant brand label.
- **Typing animation** in the prompt box (real recording).
- **Diff highlights:** green added lines, red removed line, in the editor view.
- **Animated bar chart:** dark chart card, hero bar in mint green, rivals in blue, value labels above bars, bars grow while the line is spoken. Frame: `t090_swe-bench-chart.jpg`.
- **Logo animation:** mark and wordmark dissolve in at 6.8 s, and fragment-assemble at the end.
- Palette: near-black grey background (about #161616-#1a1a1a), mint green and blue accents, white text.

## Sound

Measured, not heard.

- Integrated loudness -25.9 LUFS, loudness range 12.4 LU. That is quiet and dynamic next to social norms (about -14 LUFS).
- 0-3 s: mean -39 dB but peak -13.3 dB, so something short and loud sits inside the cold open (likely a sound sting). Unverified.
- 3-7 s mean -27.6 dB, 40-50 s mean -29.4 dB. Voice-over style level through the demo.
- Silent gaps over 1 s: 38.0-40.0 s, 41.2-42.4 s, 71.7-74.2 s (2.5 s, the log hold), 106.9-109.5 s (tail).
- Plan: re-listen once by ear to confirm whether a music bed exists before copying this lane.

## Framing and camera

- Talking head: one **locked-off wide-medium** shot, eye-level, subject centred, seated on a blue sofa in front of warm wooden steps. Shallow depth of field. No handheld, no b-roll cutaways. Caption and lower third carry all text.
- Screen recording: full browser window, 16:9, dark theme. Edit-time zooms act as the camera.
- Talking head bookends the demo (intro, return at 84.5 s, CTA), so the human frames the machine.

## Ending and CTA

- Spoken CTA over the talking head: "send us a request below and we'd be happy to forward it to Devin". No on-screen button, no URL on screen.
- Brand end card (logo, about 3 s) then silent fade to black. No end screen, no next-video prompt.

## Steal for ZAB (founder countdown series, real phone footage, comedy of nerves)

1. **Two-second spoiler cold open.** Open on the outcome, dim and wordless, for 1-2 s, then drop to the start. For the countdown: freeze on the final number or reaction first. Add one caption line so the hook is not empty (Cognition's open had none, and that is its weakness).
2. **Verb-ladder captions.** One clause per card, sequencing words ("First... After that... Here it runs into an unexpected error... Finally..."), 2-4 s each, a visible change on each card. Maps to our daily format: "Day 7. First, I send the email. Here I run into an unexpected error. Nobody replies."
3. **Pop-out card on phone footage.** Dim the wide shot to about 45% and lift the key detail (the phone screen, a notification, a bank balance) as a centred rounded card for 3-5 s. Our phone footage gets the same "look here" focus with no extra shooting.
4. **Put the failure at the midpoint and hold on it.** The error beat sits at about 55% of runtime, followed by 2.5 s of near-silence on the evidence. For comedy of nerves: cut to the shaking-hand or red-error shot, pull audio to near-silence for 1-2 s, then deliver the dry understated caption.
5. **Persistent pill title as the series label.** A small top-centre pill ("Day 7 of 30") that stays on screen the whole video gives the countdown a fixed anchor. Pair with one small disclaimer line bottom-right for tone.
6. **Hero-bar proof frame.** One brand-colour bar against grey rivals, values above bars, bars growing as the line is spoken. Use for the weekly recap (revenue, replies, followers): one animated frame, 5-8 s.
7. **Locked human bookends.** Open with a name and role lower third in the first 3 s and close on the same locked shot with a spoken CTA. For ZAB: "Founder, Day N" lower third, then a one-line spoken ask and a silent fade.

Pace adaptation: Cognition runs 5.5 s per segment for a 110 s film. For short-form we compress the same device sequence to 1.5-3 s per beat and keep the dissolves or zooms rather than adding hard cuts.

## Files

- Breakdown: this file.
- Key frames (8): `cognition-devin-launch-frames/` (`t001`, `t003`, `t007`, `t016`, `t022`, `t044`, `t090`, `t106`).
- Media (not tracked): `../media/fjHtjT7GO1c.mp4` and `fjHtjT7GO1c.info.json`.
