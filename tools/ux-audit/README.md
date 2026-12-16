# UX audit

How a site behaves when it is used. Part of the audit package. **First part: movement and sound.** It reads a
shared capture (`tools/capture`) taken with the `motion` need, and never fetches the site itself.

```bash
python3 -m zs_ux audit https://example.com/          # captures (with a clip), then audits
python3 -m zs_ux audit <capture folder>
```

- **It watches the page, not a picture of it.** For each page at phone and desktop size the capture records a clip
  of the page loading and being scrolled (needs `ffmpeg`), and logs every animation that ran (what moved, for how
  long, how many times, which properties), every layout jump, every sound or video that started by itself, and
  which animations still ran for a visitor who asked their device for reduced motion.
- **10 measured checks:** flashing (safety), layout jumps (two levels), movement that never stops, reduced motion
  respected, slow responses, animation that pushes the page around, a busy arrival, sound that plays by itself,
  looping video with no pause. Thresholds come from the team's own animation rules
  (Mish `craft/animation-discipline.md`), Core Web Vitals and WCAG 2.2; each check names its source.
- **Flashing is a safety check.** More than three flashes in one second while the page sits still (WCAG 2.3.1),
  read from the clip. In the fix sprint it carries a safety warning that the owner must confirm before ignoring.
  With no clip or no `ffmpeg` it is "Not checked", never "Passed".
- **The result:** `audit.md` and `audit.json` in the capture's `ux/` folder, in the same shape as the UI audit: one
  score, highlights, every finding with examples, every check and its result, what a person still has to look at,
  and the clips to watch.
- **Not built yet:** walking through the jobs a visitor comes to do (find, buy, book, get in touch) and the
  feedback each action gives; movement behind a click, hover or swipe; a judged review of whether the movement and
  sound suit the business; flashing below the first screen.

Tests (no browser, no ffmpeg): `python3 -m unittest discover -s tests -t .`
