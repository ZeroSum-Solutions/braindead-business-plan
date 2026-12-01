# Pair comparison: Terafab original vs repost

Original: 7676104609177423134 (2026-08-20, 2.3M views). Repost: 7698366238614932766 (2026-10-19, 39.9k views, 60 days later).
Files: `marketing-engine/research/kallaway/top-videos/tiktok/7676104609177423134.mp4` and `.../7698366238614932766.mp4`.

## Verdict
**Identical edit.** The repost is the same cut of the same video, re-uploaded as a new TikTok post. The 58x view gap (2.3M vs 39.9k) is
distribution and timing, not edit changes. The only differences found are the post caption/hashtags and the encode (a new upload, a higher bitrate).

## Evidence (all measured)

| Check | Result |
|---|---|
| Length | Both 83.968 s, 2013 video frames at 23.976 fps, 1080x1920 HEVC, AAC audio, same frame count |
| File identity | Different files (md5 differ), different TikTok upload ids (`vid:` tag differs), so a separate upload, not the same file |
| Video, every frame | ffmpeg SSIM over all 2013 aligned frames: mean 0.9906 (Y 0.9887), **minimum 0.9629 on any single frame**, none below 0.95; PSNR mean 44.7 dB, min 37.9 dB. A different edit, caption, cut, zoom or overlay would drop individual frames well below this. Offsetting B by about 0.07 to 0.09 s drops SSIM to 0.93 and 0.90, so the cuts line up with no time offset |
| Frames at matching timestamps | Side by side at 0.1, 1, 2.5, 5, 20, 40, 60, 80 s: same shot, same crop, same host pose, same caption word and position (e.g. "Elon is" at 1 s, "THE TERAFAB IS INSANE" title at 2.5 s, "in" at 5 s, "realize" at 80 s; all identical) |
| First 3 s | Identical: Musk on stage + title "THE TERAFAB IS INSANE" slides in, host captions "Elon is / now creating / the biggest / building / in / human / history", cuts at 0.50, 1.13, 1.79, 2.50 s |
| Shot list | Same 65 shots with the same start and end times (rea-video shot lists compared) |
| Audio | Decoded PCM md5 of the audio stream is **bit-identical** (`dcbc...`), and the AAC stream copy md5 is identical (`60b8...`). Same voice take, same mix, same SFX |
| SFX | Same 9 SFX events at the same times |
| Speech/ASR transcript | Identical word for word and in timing |
| On-screen text timeline | OCR text items 183 vs 184; 159 identical (time, text) pairs; the rest are OCR noise on clipped words ("INSANE" vs "nsane", "KITH" vs "KITHE") and map labels, no different words or captions |
| Encode | Original 7.6 MB at 624 kb/s; repost 10.4 MB at 890 kb/s. A re-encode at a higher bitrate, which accounts for the small SSIM loss |

## What changed

| Item | Original | Repost |
|---|---|---|
| Post caption | "Elon is creating the largest building in human history (Terafab) #ai ..." | "Elon is now creating the largest building in human history... #tech #ai..." |
| Hashtags | #ai | #tech #ai |
| Brand name in caption | "(Terafab)" in the caption text | not in the visible caption |
| Date | 2026-08-20 | 2026-10-19 |
| Edit, captions, audio, first 3 s | same | same |

## Outcome numbers

| | Original | Repost | Repost vs original |
|---|---|---|---|
| Views | 2,300,000 | 39,900 | 1.7% (58x fewer) |
| Likes | 208,400 | 3,104 | likes per view 9.06% vs 7.78% |
| Comments | 2,796 | 82 | per view 0.12% vs 0.21% |
| Shares | 15,600 | 187 | share rate 0.68% vs 0.47% |
| Engagement rate (catalogue) | 9.86% | 8.45% | similar |

The viewers who saw the repost engaged at a similar rate (likes per view 86% of the original, shares per view 69%), so the video still worked for the people it reached; it was shown to far fewer.

## What this means for the hypotheses
- H10 (repost outcomes are distribution luck): **supported** by this pair, in the sense that the edit cannot explain the gap. The cause of the lower reach is not provable from the files. Plausible factors: a re-upload of a video the account already posted, the story already seen by the same followers 60 days earlier, the news cycle moving on from the Terafab, and a caption change that dropped the brand word.
- Any claim in the playbook that "the edit decides the hit" should use the original only. Do not count the repost as an independent baseline; the framework's rule for a same-file repost applies (dissect once, replace the baseline slot from the reserves). The dissection used for both ANALYSIS.md files is therefore the same.
- Reading limits: the SSIM test proves the frames are the same within re-encode noise; it cannot see TikTok-side metadata (sound, effects used, who was shown the video).
