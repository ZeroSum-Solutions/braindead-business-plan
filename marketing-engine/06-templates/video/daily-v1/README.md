# daily-v1: the daily vertical video template

One command builds a 21 s, 1080x1920, 30 fps HyperFrames project from `plan.json`. The overlay
text, lines and captions are the twelve motion blocks in `../../motion/`; this folder only places
them in time over the footage.

## Commands (run from anywhere; Python 3.12 through uv)

    build.py build   [--plan plan.json] [--out DIR]     write the project
    build.py check   [--plan ...]                       build, then npx hyperframes@0.9.70 check
    build.py snap    [--plan ...] --at 1.5,7,14.5       stills (default output: examples/)
    build.py render  [--plan ...] [--quality draft|standard] [-o out.mp4]
    build.py qc VIDEO                                   OCR the frames of a render against the name and price gates
    build.py swap-footage CLIP.mp4 [--kind phone]       put real phone footage in, one command
    build.py --proof                                    safe-zone proof render (or `check|snap|build --proof`)
    make-rehearsal.py                                   regenerate the internal_rehearsal footage

Defaults: plan `plan.example.json`, project `assets/generated/p05-daily-v1/`, render
`assets/renders/daily-v1-rehearsal.mp4`.

## plan.json

    {"template":"daily-v1","day":1,"total":58,"duration":21,
     "hook":"Nothing works *yet*. We start anyway.",      // asterisks mark the accent word
     "footage":{"src":"footage/clip.mp4","kind":"phone","label":"..."},
     "captions":[{"w":"Three","s":3.5,"e":3.85}, ...],    // global seconds, from the transcript
     "blocks":[{"block":"lower-third","start":8.8,"dur":3.5,"vars":{"label":"..","line":".."}}, ...]}

`vars` override block variables (ids per block: see `template.json` and each block's
`params.schema.json`). Slot lengths are stretched to `dur`; the exit runs in the last 0.35 s.

## Rehearsal label and the footage swap

No team phone footage exists yet. The shipped footage is `footage/rehearsal.mp4`, the real
`hyperframes check` output of the actual build, drawn as a terminal (not a recording of a window), labelled `internal_rehearsal` in
the plan and in `assets/generated/p05-daily-v1/manifest.json`. It shows no person. It is for
rehearsal only and must not be posted as a day video.

When a phone clip exists:

    build.py swap-footage ~/path/to/clip.mp4
    build.py check && build.py render --quality standard -o ~/Inbox/.../day-01.mp4

`swap-footage` rejects a clip shorter than the plan, scales and crops to 1080x1920, sets 30 fps, strips audio, cuts to the plan
length and checks the result with ffprobe. It stores the clip as `footage/clip-<sha256 first 12>.mp4` (never overwritten by another
plan), records the full sha256 in the plan, sets `footage.kind` to `phone` and rebuilds. A build refuses a plan whose footage no
longer matches its recorded sha256.

## Gates

- Name and price (HG7), three layers. (1) Plan gate: before anything is written, `build.py` scans every
  string that can reach the screen (hook, every caption word, every block variable and default, all run together
  to catch a name split over cues) against `name`, `product_name` and `name_candidates` in `brand.json` while
  `name_approved` is false, against `price_patterns` in `claims.md` while `price_approved` is false, and against the
  banned phrases always. A violation rejects the plan and writes nothing. (2) Block gate: `name-reveal` shows
  "No name yet." while the flag is false; the counter refuses currency and percent labels. (3) Rendered-frame gate:
  `render` OCRs one frame a second (tesseract) and moves a failing render to `*.REJECTED.mp4`; `build.py qc VIDEO`
  runs it on any video.
- Every build re-syncs each block from the current `brand.json`, so revoking an approval cannot leave a stale copy.
- Hook: more than 7 words is rejected. Variables must exist in the block's schema and fit its maxLength.
- Captions: cues are typed, finite, ordered, positive-length, non-overlapping and inside a word-caption slot, or the
  plan is rejected. The builder measures the text (Inter 700, 64 px, 660 px box) and starts a new chunk before any
  line count above two.
- A block may appear more than once; repeats get their own composition file and id (`lower-third-1`).
- `--out` must be empty, missing or marked `.mb-generated`; it may never be, or contain, a source folder.
- Safe zone: text below y 840 ends at x 780 (the caption band). `check` runs the tiktok, reels and
  shorts safe-zone pass. The zone is adopted, not yet confirmed on a phone: see
  `05-brand/references/PHONE-CAPTURE-NEEDED.md`.

## Examples

`examples/frame-*.png` and `examples/contact-sheet.jpg` are stills of the rehearsal build at
0.1, 1.5, 5, 7, 10.5, 14.5 and 19.5 s.
