# Joseph (@josephvideoediting) - "I Trained Claude on the Most Addictive Editing Style!" - notes

Source: https://www.youtube.com/watch?v=TxiP5B4TzTU (21:13, published 2026-11-27).
Local files (all in `sources/`): `joseph-kallaway-style.mp4` (1080p), `joseph-kallaway-style.info.json`,
`joseph-transcript.txt` (mlx-whisper large-v3-turbo, [mm:ss.s]; a label like 05:60.0 means 06:00.0),
`frames/f_NNNN.jpg` (every 5 s; frame N = (N-1)*5 s), `frames/key/*` (full-res grabs, `palette_207s.png`).
All timestamps are video timestamps (mm:ss). "CLAIM" = Joseph's assertion, untested - to test later.
Whisper mishears "Kallaway" as "Callaway"; normalised here.

## 0. Framing
- 00:00-00:54 Hook. Kallaway = "short-form content expert", 270k followers in <9 months (00:00-00:10, 01:11). Joseph: style "makes the viewer addicted to watching till the end". Video promise: break down style, build Claude skill, edit a raw podcast clip.
- 01:45-02:16 Core finding (CLAIMS): Kallaway animations can't be grouped by category, instead "17 scene types"; "only 28% of his videos are A-roll and text scenes, 72% is full-screen animation"; "switches to a new element or entirely new scene every 0.5 or 1 second" (02:04-02:16). Method of the "simple analysis" not shown.
- 08:02-08:30 Pitch: if you only make pretty videos AI replaces you; editors who understand content psychology win clients "in 2027".
- 08:35-09:24 Sales: "Ultimate AI Editors" program, launch Jan 5; has an educational talking-head masterclass, premium viral reels masterclass, Kallaway style masterclass (in progress); 4 skills now: educational talking head, premium viral reel, Kallaway, premium podcast clipper (13:54-14:12). Skill is NOT public.

## 1. The 5 design fundamentals (02:23-04:18; Figma annotation slides 02:30-04:00)
Joseph's point (04:00-04:18): every scene type is just these five fundamentals in a different format. Note: Joseph gives almost no numeric specs; where I sampled pixels it is from his own illustration slides, not Kallaway's reels.

1. **Layout (02:36-02:55)** - vertical 9:16 frame, three zones, identical in every animation:
   - upper third: cinematic text/title; centre: the animation/visual ("diagram or real asset"); lower part: masked-out speaker cut-out over a background (the "A-roll card" ~ bottom quarter-third, head poking above its card per the design-rules mock). Rationale CLAIM: viewer sees what they will learn, a visual of it, and the speaker saying it at once. Figma callouts: "Text up top / Avatars rotating in a circle / A speaker at the bottom" (~04:20, frame f_0054). No pixel grid or margins stated.
2. **Cinematic text (02:55-03:07)** - "one simple sans font", ~6-7 words, bold two-line headline, "important phrase at the bottom" in italic serif (see "In Content Speed To *Value* Wins", ~03:00; "The *Bullseye* Of Content"; "The Fandom *Funnel*": sans bold + one italic serif word), usually a red underline under the emphasised phrase; also red-filled box behind key word in titles ("The First *View Ceiling*", "Weekly Analysis" on red chip). Claimed font in skill assets: Inter Medium + Inter ExtraBold (`assets/Inter-Medium.ttf`, `Inter-ExtraBold.ttf`, ~13:41 / 13:38-13:45 in the Finder mock). Sizes not stated. Bottom: one-word spoken-word caption under the visual (frames show single words "pain", "same", "buckets").
3. **Colour palette (03:07-03:28)** - "this is what really makes the style": ground colour = dark gray OR light off-white for backgrounds/most elements, plus one red accent used ONLY on the single focus object per scene. Swatches shown 03:20-03:28 (labelled "Off-white / Dark gray / Red accent", no hex given in video). Sampled from the slide swatches at 03:27 (compressed video, treat as approximate): dark gray **#111111**, off-white **#E0E0E0**, red **#D6161C**. Design-rules mock (13:25) says: "Ground: near-black or off-white blueprint. One deep red accent per scene." Joseph claims this came from "hundreds of Kallaway designs" (03:11).
4. **Backgrounds (03:28-03:43)** - two: (a) dark: dark-gray dotted texture + vignette (annotation "Dark gray / Dotted texture / Vignette", ~03:35 frame f_0043); (b) light: off-white with simple half-tone texture and a grid that fades out in the middle. Skill assets include `bg-dark.jpg`, `bg-light.jpg` (~13:38).
5. **Shape theory (03:43-04:00)** - circles = profiles/avatars; rounded squares everywhere; pill shapes = emphasis (e.g. red "Hire" pill button); corner radius **always 20 px**; stroke **always thin** (annotations "20 px corners", "Thin stroke", ~03:55); modern, clean. Extra from design-rules mock: "Thin lines, deep glow" (red glow on funnel/brain/lines).

### Skill `design-rules.md` mock (13:25-13:28; frame `frames/key/rules.jpg`)
Shown as a stylised graphic - likely illustrative, not the real file. 10 rules: 1 Ground near-black or off-white blueprint; 2 one deep red accent per scene; 3 title up top: bold tight sans, red box on the key word; 4 a literal diagram or a real asset in the middle; 5 speaker card at the bottom, head poking out; 6 the spoken word as a one-word caption; 7 real UIs, real logos, real proof; 8 never more than one idea on screen; 9 equal gaps, centred heroes; 10 thin lines, deep glow.

## 2. The 17 scene types (04:18-07:49; reference folder names confirmed on screen at 13:30-13:38)
| # | Scene type | Time | One-line description (Joseph) |
|---|---|---|---|
| 1 | One object showcase | 04:18 | Text on top, real object/document with rounded corners in centre, A-roll bottom; used to show a real object/doc, adds credibility. |
| 2 | iPhone / video showcase | 04:30 | Text up top, iPhone or rounded-corner video centre; when he talks about content / a video style to see. |
| 3 | Multiple videos showcase (circular previews) | 04:43 | Title top, speaker bottom, rounded avatars rotating in a circle around an object; for creators or multiple reels. |
| 4 | Listicles & chapters | 04:55 | Round-rect text rows or a funnel shape as chapter; shows video progression. |
| 5 | Script animations | 05:11 | Big script box in centre, coloured words for emphasis; used when he mentions storytelling or content of any kind. |
| 6 | Graphs & numbers | 05:24 | Simple UI graph, coloured line; shows progress/growth. |
| 7 | Personal brand | 05:35 | Real-looking Instagram profile cards; for personal brand / profile showcases. |
| 8 | Claude & AI prompts | 05:46 | Claude prompt box or Claude documents with rounded corners centre; when he mentions a prompt/doc he built. |
| 9 | Element pipeline | 06:14 | UI elements/logos joined by lines = automations, systems, workflows. |
| 10 | UI elements & selectors | 06:27 | Rounded UI/round shape layers highlighted with a glow; when describing options to choose from. |
| 11 | User illustrations | 06:39 | User icons spread in a field, coloured by animation logic; audience and how audience reacts (Joseph's favourite). |
| 12 | Brain animations | 06:51 | Realistic 3D brain with icons/text; mind or psychology of the viewer. |
| 13 | Circular lines | 07:01 | Concentric circular lines with users or illustrations; correlation between an element and the centre. |
| 14 | Line roadmap | 07:11 | Dots joined by a line, gaps filled in; storytelling or a roadmap. |
| 15 | Calendar animations | 07:19 | Calendar UI centre; days/months react to what he says. |
| 16 | Artistic illustrations | 07:28 | Drawings as metaphors (bullseye, road, horses). |
| 17 | CTA end card | 07:41 | Cinematic text "comment the word" plus visual of the thing (YouTube preview or document); present in every video. |

Order matches the skill's `references/` folders `01 One object showcase ... 17 CTA end card` (13:30). Each folder contains per type: `design.png`, `keyframes.png`, and `how-it's-made.md` (~13:33-13:38). Joseph says the text/colour/background/layout are identical across all (06:02).

## 3. Reference Kallaway reels (as visible in Joseph's Figma board, no dates/URLs/handles shown)
He says 20 reels downloaded from Kallaway's Instagram (10:11-10:18; the Claude prompt shows 20 thumbnails 12:40). Names/dates are not given by Joseph. On-screen titles legible in the frames (approx. timestamps; title text of the reel's cinematic headline, so these are headline text, not necessarily the post titles):
- "The Fandom Progression" (funnel, super-fan) ~02:40, 03:20; also "The Fandom Funnel", "The Fandom Formula / Vibe Magnets" ~05:50
- "Break Through Your View Ceiling" (pyramid, 94 / 100k / 10,000 / 1,000 views) ~03:00; "The First / Third / Fourth View Ceiling" (script box; $2.5M revenue graph; "999,985") ~04:25-05:30
- "The Bullseye Of Content" (target, "Specific topic") ~02:55, ~08:25 (07:55-08:00)
- "Lead Funnels" (content card) ~02:55
- "In Content Speed To *Value* Wins" (text sample) ~03:00
- "Hire an A Tier Video Editor" (profile card with red "Hire" pill) ~03:00, 03:55
- "Oral Surgeon" (dark bg, glow avatar + red label) ~03:30
- "Weekly Analysis" (dashboard + phone) ~04:20
- "Specificity" (photo in rounded card) ~04:30; "6 Words To Hook Any Viewer" (phone UI) ~04:35; "6 Hook Power Words" (rotating video cards; Figma board "01 6 Hook Power Words" 11:20/11:45)
- "The Science Of Creating Superfans" (concentric circles + TikTok avatar) ~04:40
- "The Modern Content Stack" (avatar nodes) ~04:45
- "Full Content Team Handbook", "Comment \"borsemen\"" (name partly illegible), "Reverse-Engineer What Works" (document cards) ~04:05 / 04:15
- "This Is The Formula I Use To Write Viral Scripts" (Muse Script) ~05:20
- "If you want to scale on social media" (IG profile mock), "Claude Setup Strategy" (Claude prompt/doc), "The Missing Bridge to Claude" (IG/TikTok/YouTube logos -> pipeline) ~05:45-06:20
- "Super Addicting Story", "Headfake", "Big Question" (infinity loop, Rehook, Stakes) ~06:30-07:10; "This Is The Secret Formula To Tell Great Stories" (roadmap) ~07:15; "How To Plan Your Next 60 Days Of Content" (calendar) ~07:20; "2 Videos Per Week For Each Bucket(s)", "Build 3 Content Buckets", "STEP 1" ~07:25
- "The Headfake" (road/lights artwork) ~07:35; "Comment \"Fandom\" To Get This Video" (CTA end card w/ purple "Data-Driven Topic Selection" preview) ~07:40
- Figma boards per reel visible at 11:20: "01 6 Hook Power Words", "02 The Fandom Funnel", "03 Addictive Storytelling", "04 221 Content S..." (title cut off) - these 4 are the only reel-level names visible; the board has 20 columns total (11:25).
Another reel: "Every Business Comes Down To 3 Simple Things" is NOT Kallaway's - it is Joseph's output for the demo (19:00).
To dissect: the above headline texts are best search keys on Kallaway's Instagram (@kallawaymarketing, per a commenter handle) - no URLs or dates given anywhere.

## 4. Workflow (10:07-20:00)
### 4a. Training Claude (09:38-14:00)
1. 09:44 Goal: give Claude a raw video + a plan -> full Kallaway edit incl. sound design.
2. 10:07-10:18 Download ~20 of the "most stunning" Kallaway edits from his Instagram into a `reference` folder.
3. 10:20-10:34 Claude must learn 3 things: (1) how designs are put together, (2) how animations are made, (3) which animations are used when (the psychology).
4. 10:47-11:13 Figma board "Kallaway's Editing Style": per reference video watch, screenshot each scene he likes, drag into a board per video (20 boards).
5. 11:13-12:30 Table to the right: columns **Type of scene | Design | Animations | When it was used**. Group similar scenes across all 20 videos by type (e.g. script animations), then annotate: design ("Thin UI, dark background, cinematic text, round boxes"), animation ("text pop-up, slide-in for the UI, glitch for elements"; per-example "Counter ticks up, page fills with lines, card pushes in" ~12:15-12:25), and when/why ("Where: when he explains a script or a hook. Why: the viewer sees the real words"). Sample table rows ~12:25: Script animations, Graphs & numbers ("Green line on a dark card, big white number, thin axis lines" / "line draws left to right, number counts up, card slides up"), Brain animations ("Glowing 3D brain, black void, red = the problem" / "brain fades in, slow push in, turns red on the word"), Listicles & chapters ("Numbered dark rows, red highlight bar, serif + sans title" / "rows stack in, highlight moves down, the others dim").
6. 12:48-13:12 In Claude Code (Opus 5.5 shown in UI): attach the 20 videos + the Figma file; prompt: "I want you to learn the Kallaway editing style. The following are 20 reference videos... the Figma board contains each reference broken down into images. A detailed breakdown of the 17 types of animations..., a breakdown of the design rules on each one, a breakdown of the animation rules for each type, and a breakdown for when it was used and why. Study all of these and write the full Kallaway style skill."
7. 13:12-13:45 Result: skill folder "Kallaway Editor Skill": `SKILL.md`, `rules/` (design-rules.md, animation-rules.md), `references/` (17 folders; each has `design.png`, `keyframes.png`, how-it's-made breakdown), `assets/` (fonts Inter Medium/ExtraBold, `bg-dark.jpg`, `bg-light.jpg`). "Takes some time". In the later run Claude loads skill `kallaway-editing-style`, reads `SKILL.md`, `references/rule-book.md`, `references/scene-recipes.md` (15:05-17:50 UI mock, "Read 6 skill files") - names in the demo differ from the Finder mock, so the real structure is uncertain.
### 4b. Using it on a raw clip (14:20-19:32)
- 14:24-14:40 Input: horizontal podcast clip of Kallaway (~49 s, "Raw Clip.mp4"); horizontal so the speaker can be masked out of background and placed in the bottom area.
- 14:40-14:49 Model: Opus 5.5, high effort. CLAIM: "Opus is still better in editing compared to Fable since most of the thinking is actually being made by the skill".
- 14:53-15:21 **Planning doc** (a custom HTML tool "Kallaway plan", Export .md / Copy my plan; 24 transcript lines each with timing tag HOOK / 1 - OFFERS / 2 - FUNNELS / 3 - TRAFFIC / WHICH FIRST): script lines on the right, free-text box + "Kallaway library" reference-image slot per line on the left. CLAIM: "like building a house without a plan"; 15 min of planning -> "10x better results".
- 15:39-18:00 Example plan lines (all with reference screenshots from the 17-type library): hook: funnel shape split into Offer/Funnels/Traffic + cinematic text with underline (15:48); fade funnel -> user icon with field of user icons (audience) (16:01); white circle closes in, selects group, buyer icon pops (16:09); transition lines "snap to A-roll + text" (16:34, 17:23); white theme: two user icons linked with cornered lines exchanging money (16:39); automation pipeline: video of Kallaway -> line -> UI button -> Gmail icon -> money icon (17:00-17:14); funnel replay + brain + user icons dragged in + audience map + question on black (17:39-17:55).
- 18:04-18:30 "Copy plan" pasted into Claude. Claude loads skill, reads rules, creates a **Remotion project**, **masks out the speaker and tracks him into the lower third** (18:21: "masks out Callaway and tracks him to place him in the lower thirds"; method e.g. which model not shown - frame at ~18:20 shows a checkerboard cut-out), builds hook first, sends preview stills for approval, then continues scene by scene (18:26-18:59: hook previews, A-roll transitions, white user scene, white automation, offer/brain scene, user map/question, final scenes), then renders the full project. Output file: `src/edit3/Hook.tsx` visible in the UI mock.
- 19:03-19:24 **Sound design**: after he approves the render, Claude builds a **cue sheet** (every on-screen event with its time and the SFX assigned), then adds each SFX one by one, renders 1080p. No SFX library/names or dB levels shown.
- 19:32-20:19 Final edit shown (note: this section's colour theme alternates dark/white backgrounds).
### 4c. Misc.
- Tools shown in a dock mock ~10:35 (Claude, Premiere, After Effects, Figma, Instagram etc.) are decorative.
- Commenters: Joseph's own video was edited with Claude - a viewer asks; unanswered in what I read.

## 5. Why-it-works claims (all CLAIMS to test)
1. Retention: constant visual change every 0.5-1 s keeps viewers watching to the end (02:10, 00:10).
2. 72% full-screen animation vs 28% A-roll+text (02:04) - he counted across "a lot of viral videos"; our teardown of 20 reels can verify.
3. The same 3-zone layout lets viewer read the concept, see its visual, and see the speaker simultaneously (02:43-02:55).
4. What is shown on screen does a "storytelling" job: each scene type matches the spoken idea (credibility for real objects, growth for graphs, psychology for brain, audience for users...) (08:02-08:10; "when it was used / why" table 12:17-12:45).
5. Strict consistency (one font family, one red accent on a single focus object, 20 px radius, thin strokes) produces a recognisable brand look and tells the eye where to look (03:19-03:28, 03:56).
6. Real UIs, logos and documents add credibility (04:26, 05:37).
7. Planning (scene per line + references) beats prompting freely: "10x" (15:13-15:26).
8. Skill carries the thinking, so a cheaper model is fine (14:44).
9. Skill-based approach generalises to "any editing style" (00:47).

## 6. Did Joseph publish the skill / repo / Figma?
No. Description (checked) contains only a pitch paragraph, a scripture quote, and socials: Instagram instagram.com/josephswork, X x.com/josephsvideo - no GitHub, repo, Figma or download link. 50 comments read (yt-dlp, no pinned comment): several asked "Where is the skill?" / "share Figma file" and no reply from Joseph appears; others call it a course funnel (skill is a paid "Ultimate AI Editors" benefit launching Jan 5). One commenter @kallawaymarketing wrote "yikes" (account name matches Kallaway's brand handle, not verified).
Comment worth noting: a viewer says the 28%/72% figure surprised them, another that the video itself seemed edited by Claude (text shake). Nothing downloaded or run from any linked site.

## 7. Could not extract
- No transcript from YouTube (skipped; local whisper used - mis-hears "Kallaway" and some names).
- No hex codes, font sizes, safe-area margins, speaker-card dimensions, stroke widths, or animation durations/easings stated; hex above sampled by me from Joseph's slide swatches (approximate, JPEG/H.264 chroma).
- No Kallaway reel URLs, dates, or titles - only headline text on-screen; only 4 Figma board names legible; the "20 reference videos" list is not enumerated.
- Real skill files (SKILL.md, rules, per-type "how it's made") are only shown as stylised mocks; contents not readable except the 10-rule design-rules mock.
- Speaker masking technique/model, SFX names/levels, and the Remotion component code are not shown beyond UI mocks.
- 28%/72% and 0.5-1 s switching stats have no shown methodology.
