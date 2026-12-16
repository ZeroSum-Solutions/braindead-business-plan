# UX audit

How a site behaves when it is used. Part of the audit package. It covers **movement and sound** and **getting
things done** (a walkthrough of the site). It reads a shared capture (`tools/capture`) taken with the `motion` and
`journeys` needs, and never fetches the site itself.

```bash
python3 -m zs_ux audit https://example.com/          # captures (with a clip), then audits
python3 -m zs_ux audit <capture folder>
```

- **It watches the page, not a picture of it.** For each page at phone and desktop size the capture records a clip
  of the page loading and being scrolled (needs `ffmpeg`), and logs every animation that ran (what moved, for how
  long, how many times, which properties), every layout jump, every sound or video that started by itself, and
  which animations still ran for a visitor who asked their device for reduced motion.
- **It walks the site the way a visitor would** (`fix-engine/preview-js/journeys.mjs`), from the entry page at phone
  and desktop size: opens the menu, presses the main button, goes Back, finds the way to get in touch and the way to
  buy, book or see prices and follows each, types a wrong email into a form, and asks for a page that doesn't exist.
  **Nothing is ever sent, bought or booked**: only reads leave the browser, and a button that could buy, send or
  sign something is not pressed (the report says so).
- **14 walkthrough checks:** the menu opens, has a name, reports its state and closes on Escape; the main button
  does something; Back works; contact can be found and its page offers a way to reach the business; the offer can
  be found and its page shows a next step; the site answers a press within a second; a form catches a wrong email;
  a missing page answers 404 and helps the visitor carry on. A journey that doesn't apply (no form, a menu that is
  already showing) is "Not checked" with the reason, never "Passed".
- **10 movement and sound checks:** flashing (safety), layout jumps (two levels), movement that never stops, reduced motion
  respected, slow responses, animation that pushes the page around, a busy arrival, sound that plays by itself,
  looping video with no pause. Thresholds come from the team's own animation rules
  (Mish `craft/animation-discipline.md`), Core Web Vitals and WCAG 2.2; each check names its source.
- **Flashing is a safety check.** More than three flashes in one second while the page sits still (WCAG 2.3.1),
  read from the clip. In the fix sprint it carries a safety warning that the owner must confirm before ignoring.
  With no clip or no `ffmpeg` it is "Not checked", never "Passed".
- **The result:** `audit.json` in the capture's `ux/` folder, and the page a person reads, built by the fix engine
  (`zs_fix report`); no markdown report is written. Same shape as the UI audit: one
  score, highlights, every finding with examples, every check and its result, what a person still has to look at,
  and the clips to watch.
- **Not built yet:** journeys deeper than one or two presses (a full checkout needs the owner's test mode);
  movement behind a click, hover or swipe; a judged review of whether the movement, sound and wording suit the
  business; flashing below the first screen.

Tests (no browser, no ffmpeg): `python3 -m unittest discover -s tests -t .`
