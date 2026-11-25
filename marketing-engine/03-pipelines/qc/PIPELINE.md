# qc

Measures a rendered cut. Every check reads the shipped file: the container is probed, the audio is re-transcribed by a
separate whisper run with no script, frames are sampled and OCR'd. Nothing here changes a video.

## Commands

    bin/engine qc run <pack folder> [--no-write]      all checks, writes qc.json, exit 1 when a required check fails

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 container | ffprobe | final, proxy | 1080x1920, H.264, yuv420p, 30 fps, 20 to 45 s, proxy 4 MB or less | qc-inspector | none |
| 2 cuts | silencedetect, blackdetect, freezedetect, frame diffs | final, edl, words | cut in silence, dead air, black, freeze, repeat, a visible change every 4 s | qc-inspector | none |
| 3 captions | whisper re-transcription, pixel worker | cues, final audio, frames | WER 2% or less, offset median 80 ms or less and p95 200 ms or less, safe zone, contrast, font | qc-inspector | none |
| 4 hook and ending | tesseract on frames | final | hook visible by 0.5 s and held to 1.5 s, first word by 0.4 s, day label, ending question | qc-inspector | none |
| 5 loudness | ffmpeg ebur128 | final | -14 LUFS plus or minus 1, true peak -1 dBTP or lower | qc-inspector | none |
| 6 truth | loudness curve per caption word | cues, hyp, curve | every caption word audible; lost negation is a hard fail | qc-inspector | an editor decides a lost content word |
| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |

## Limits (written into qc.json)

- The offset is measured against word times laid by the same loudness method that timed the captions, so an independent
  onset check sits beside it.
- Contrast uses the 95th-percentile background luminance around the caption box in sampled frames.
- A scan can miss a secret; the human tick stays open until a person closes it.
