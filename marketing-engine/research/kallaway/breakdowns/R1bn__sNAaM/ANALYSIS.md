# R1bn__sNAaM: Nolan stunts / Oppenheimer bomb (YouTube Short, 8.6M views, 3,583x Shorts median)

Reviewed by claude (VLM pass merged, 52/52 shots). Sources: `video/timeline.md`, `video/transcript.vtt` (ASR corrected against on-screen captions), frames and `storyboard.jpg`. Catalogue date 2026-11-29. TikTok twin 7262156987398409514: 5.0M views, 10.05% engagement, 11.7k shares (0.23%), posted 2023-08-01, 61 s there vs 59.9 s here.

Corrections to the tool: it labelled 85% of the video "AI-generated"; wrong. After review: 13 full-frame shots are the host on camera, 37 are split-screen (borrowed movie, behind-the-scenes and press clips on the top half, host on the bottom half), the last two are full-frame film/news footage. No AI video. The voice is the host's own on-camera voice, not TTS. ASR fixes: "McConahy" = Matthew McConaughey, "Joseph Gordon Levis" = Joseph Gordon-Levitt, "dark night" = The Dark Knight, "antenna tenant" = Tenet, "fourth on the list" is the on-screen "4th on the list". The film edge-code strings at the top of the Oppenheimer clips ("229-1779+13") belong to the source footage, not to the edit.

## 1. Hook (0 to 3 s)
| Variable | Value |
|---|---|
| Spoken, first 3 s | "You know this epic scene from Oppenheimer, Christopher Nolan wanted to drop a ..." (the sentence runs on: "...a real bomb to film it because he doesn't believe in CGI at all", ends 6.5 s) |
| On-screen text 0-3 s | 0.0 "You know this" / 0.3 "epic scene" / 0.9 "from Oppenheimer?" / 2.0 "Christopher Nolan" / 2.5 "wanted to drop" (then 3.0 "a real bomb"). Same words as the voice; no second message |
| `hook_visual` | 0.0: host close-up, hand raised, eyes to camera. 0.3: Trinity-test desert wide (film still). 0.9: fireball. 1.8: host with Nolan photo inset at bottom-left. 3.0: Nolan on set, orange light. First frame is a face; the object (explosion) is on screen from 0.3 s |
| `hook_type` | `curiosity_gap` (shared-knowledge opener "You know this scene" plus a surprise fact); secondary `bold_claim` ("wanted to drop a real bomb") |
| `hook_named_entity` | Oppenheimer at 1.0 s, Christopher Nolan at 2.0 s |
| `hook_number` | None in the hook. First number: "fourth on the list" at 8.6 s, first price "$100,000" at 18.5 s |
| `time_to_first_cut_s` | 0.33 |
| `shots_in_first_3s` | 4 (shot 5 starts at 3.05 s) |
| `time_to_topic_clear_s` | 2.0 (Oppenheimer + Nolan on screen); full claim at 6.5 s |

## 2. Rhythm and picture
- `duration_s` 59.9, `shot_count` 52, `cuts_per_10s` 8.5 overall; by third: first third (0-20 s) 23 shots = 11.5/10 s, middle 17 = 8.5, last 12 = 6.0. The pace slows down.
- `median_shot_s` 1.0, `longest_shot_s` 3.84 (shot 52, the closing fact card: Dark Knight hospital explosion). Next longest 2.5 s (shot 50).
- `talking_head_share`: host visible on camera in 90% of the runtime (all except the last 5.9 s); full-frame host only 27% (15.9 s, 14 shots incl. the Nolan-photo inset). `broll_share` 73% (44 s of borrowed film/news/stock clips, tool agrees: 44.0 s), `broll_source` movie scenes, behind-the-scenes stills, one press photo, no screen recordings, no 3D, no AI.
- `layout`: `mixed`, dominated by split screen (top ~55% clip, bottom ~45% host).
- Pattern: alternates "host full frame" on setup/joke lines and split screen on every proof line. Full-frame shots at 0, 4.8, 7.2, 11.9, 16.1, 20.8, 25.8, 31.8, 34.0, 41.0, 45.0, 47.2, 51.3 s: each is the first words of a new beat ("Because he", "But here's", "You remember", "Well fake corn", "Or how about", "I thought", "Turns out", "He actually", "Every one", "But here's", "He says...").
- Scene types (Joseph's 17): mostly `none` (borrowed film clips with host below). `1 one-object showcase` for shots 3, 11, 46 (single explosion), `3 multiple-videos showcase` for 8 (two CGI stills), `4 listicle and chapters` implied by "4th on the list" at 12-15 but with no visual list. Fit rate: about 5 of 52 shots at best; scenes 5-17 never appear. Escalation note from FRAMEWORK section 5: fewer than half fit, consistent with "two content lines".
- Camera motion: the host half is locked-off; the clips carry the camera moves (push-ins, chase footage).

## 3. Text and captions
- `caption_style`: 2 to 3 words per chunk, yellow fill with red/orange outline, middle of frame (about 64% height, on the host's chest) for spoken-word captions; keywords highlighted brown. Extra "label" lines placed at about 49% height over the clip. 25 subtitle lines, 52 labels, 3 counter strings (the film edge codes).
- `caption_coverage` about 95% of speech. `keyword_labels`: none separate from captions. `text_events_per_10s` 13.4 (80 cues). The final card is the only block text: "Christopher Nolan really blew up a hospital for this scene in The Dark Knight" (57.8 s, 2.1 s).
- Design fundamentals: layout thirds no (it is a half/half split), cinematic text no, red accent palette no (yellow/orange), dotted background no, shape theory no. This is the news-explainer look, not Joseph's animated style.

## 4. Sound
- Voice: on-camera human, 195 wpm from transcript words (195 words), voice on 72% of duration by the tool (it counts pauses and the final fact card).
- Music: 117.5 BPM (tool, F major, may also be 58.7 or 234.9), enters 1.5 s, section changes 4.0, 12.0, 19.5, 52.0 s, hard cut at 59.0 s. Source unknown (library bed likely). 20% of cuts on beat (chance 16%): cuts are driven by sentences, not the beat.
- SFX: the tool lists 2 pops (5.8 s, 55.8 s); not verified by ear, treat as about 0.3 per 10 s and unreliable. No whoosh or riser audible in the transcript data.
- Silence beats: none above 0.4 s; speech runs 0.04-16 s in long run-ons.

## 5. Story
Beats (timestamps in seconds):
| t | beat | line |
|---|---|---|
| 0.0 | hook | "You know this epic scene from Oppenheimer" |
| 2.0 | stakes | Nolan "wanted to drop a real bomb" (claim never substantiated in the video) |
| 4.8 | context | "he doesn't believe in CGI at all" |
| 6.5 | twist/rehook | "but here's what's crazy. This explosion is like fourth on the list of the wildest stunts" |
| 11.9 | proof 1 | Interstellar: $100,000 and 500 acres of real corn, harvested and sold (12.9-24.4) |
| 25.8 | proof 2 (rehook "Or how about") | Inception rotating hallway: "I thought... turns out" rebuild (34.0-41) |
| 41.0 | proof 3 and 4 | crashed truck (Dark Knight), blew up a plane (Tenet) |
| 44.9 | implication | "every one of his stunts, absolutely real" |
| 47.2 | rehook | "but here's the spookiest part, the real reason Nolan doesn't believe in CGI" |
| 51.3 | payoff | "he says it doesn't feel threatening enough when you watch it back" (85.6% of duration) |
| 54.0 | button | silent full-frame hospital explosion + fact card |

- `rehooks`: 6.5 "but here's what's crazy", 11.9 "You remember...", 25.8 "Or how about...", 34.0 "I thought... turns out", 47.2 "but here's the spookiest part". Five in 60 s, one every 11 s.
- `open_loops`: "real bomb" and "fourth on the list" open at 3-12 s; the bomb question is never answered. At 25%: 1 open (4th-on-list ranking), at 50%: 1 (the list), at 75%: 1 (the spookiest part).
- `numbers_count` 3 spoken ("fourth", "$100,000", "500 acres"), none on screen. `ending`: `hard_stop` on a visual fact card. `cta`: none. `brand_mentions`: no sponsor; film titles named 6 times, first at 1.0 s.

## 6. Topic and outcome
`topic_angle`: `business_of_celebrity`-adjacent, closest is "celebrity director trivia" (film, not business; the only money is $100,000 and 500 acres of corn). `viewer_stake`: `fandom` / `wonder`. `share_trigger`: `fan_identity` + `debate` ("send to the Nolan fan"). Views 8.6M (3,583x Shorts median); TikTok twin 5.0M, share rate 0.23% (low next to the 0.56% organic median), engagement 10%. Class: organic hit (the only Short with a high-engagement TikTok twin).

## Why it worked
1. **Famous object first, claim second.** A recognisable fireball is on screen at 0.9 s and a "real bomb" claim is stated by 3.0 s; a person with zero context knows the topic by 2 s. Supports H1 (object hook), partly: frame 1 is the host's face, so "visible within 1 s" holds only from 0.3 s.
2. **Counted rehooks every ~11 s and a held-back "real reason".** "Fourth on the list", "Or how about", "I thought... turns out" and "the spookiest part" keep a promise open until 51.3 s (86%), then a silent hard-stop card. Supports H3 (twist at 6.5 s, again at 25.8 s, and before 40%) and H8's ending half (hard stop, no CTA). The headline number is not held back, there is none; the biggest figure ($100,000) lands at 18.5 s (31%), so H8's "number as payoff" is not tested here.
3. **Picture changes with every sentence.** Median shot 1.0 s, longest 3.84 s, a new borrowed clip per phrase. Supports H9. Pace (8.5 cuts/10 s) is near Neymar's 8.9 and Messi's 7.2, so it is table stakes (H4 supported, not the differentiator).

Counter-evidence: H2 (share trigger) is only weakly supported; the 5.0M TikTok twin has a 0.23% share rate, 2.4x lower than the organic median, and a comment-and-like driven profile instead. The reach looks like entertainment/fandom virality, not "send to a friend". H7 (low talking-head share) is contradicted in its strong form: the host is on screen 90% of the time (split screen); only the full-frame share (27%) is low. Caveat: the "real bomb" claim is repeated in the hook but not backed up in the video; it still produced the highest view count (n=1).

```json
{
 "id": "R1bn__sNAaM",
 "duration_s": 59.9,
 "shot_count": 52,
 "cuts_per_10s": 8.5,
 "median_shot_s": 1.0,
 "time_to_first_cut_s": 0.33,
 "shots_in_first_3s": 4,
 "hook_words": "You know this epic scene from Oppenheimer, Christopher Nolan wanted to drop a real bomb",
 "hook_text_overlay": "You know this / epic scene / from Oppenheimer? / Christopher Nolan / wanted to drop (repeats the voice)",
 "hook_type": "curiosity_gap",
 "time_to_topic_clear_s": 2.0,
 "talking_head_share": 0.9,
 "broll_share": 0.73,
 "layout": "split_screen",
 "caption_style": "2-3 word chunks, yellow fill with orange/red outline, mid-frame on host chest, brown keyword highlight, extra labels over the clip",
 "text_events_per_10s": 13.4,
 "voice_wpm": 195,
 "music_bpm": 118,
 "sfx_per_10s": 0.3,
 "beats": [[0.0,"hook"],[2.0,"stakes"],[4.8,"context"],[6.5,"twist"],[11.9,"proof"],[25.8,"proof"],[41.0,"proof"],[44.9,"implication"],[47.2,"twist"],[51.3,"payoff"],[54.0,"payoff"]],
 "rehooks": [[6.5,"but here's what's crazy"],[11.9,"You remember..."],[25.8,"Or how about..."],[34.0,"I thought... turns out"],[47.2,"but here's the spookiest part"]],
 "numbers_count": 3,
 "payoff_time_pct": 85.6,
 "ending": "hard_stop",
 "cta": "none",
 "brand_first_mention_s": 1.0,
 "brand_mentions": 0,
 "topic_angle": "celebrity_director_trivia",
 "viewer_stake": "fandom",
 "share_trigger": "fan_identity",
 "scene_types": ["none","one-object showcase","multiple-videos showcase"]
}
```
