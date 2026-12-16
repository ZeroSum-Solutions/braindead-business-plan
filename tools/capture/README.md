# Shared capture: one visit to a site that every audit reads

The audits must be in depth and miss nothing. Where one visit to a page can serve two or more audits, it does,
to save time, energy and cost. Never at the expense of depth or quality.

```bash
python3 -m zs_capture plan --for ui,sec,a11y                 # what those audits need, and the loads a shared capture saves
python3 -m zs_capture site https://example.com/ https://example.com/about --for ui,sec,a11y
python3 -m zs_capture site https://example.com/pricing --for ui --into <capture folder>    # top up: only what is missing
python3 -m zs_capture show <capture folder> --check ui,store # what it holds, its age, its cost, and whether it is enough
```

- **What is collected**, per page and per screen size (phone 390x844, tablet 820x1180, desktop 1440x900): the server's
  own response and headers (`html`), the page after its scripts ran (`rendered`), a picture of the first screen and
  of the whole page (`screenshots`), measurements of everything on screen (`layout`: text, headings, links, buttons,
  fields, images, fixed bars, with their position, size, font and colours), every request the page made
  (`network`), load times (`timing`), and the page in use (`motion`: a clip while it loads and is scrolled when
  `ffmpeg` is installed, every animation, layout jump and self-starting sound, and one extra load to see what still
  moves for a visitor who asked for reduced motion). Only what the audits named need is collected.
- **Each audit declares what it needs** in `AUDIT_NEEDS` (`zs_capture/capture.py`). `plan` takes the union.
- **Depth comes first.**
  - `ensure(capture, "ui")` raises `Missing`, with the list of gaps, when a capture lacks a page, a screen size or a
    kind of data that audit needs. The audit then tops the capture up or makes its own. Nothing is guessed.
  - A view that failed to load is a gap, never a pass. A failed reload never replaces a good view.
  - Every page is loaded fresh for every screen size. A resized desktop page is not what a phone visitor gets.
  - A capture has an age: the age of its oldest view. An audit that needs a live answer passes `max_age`.
- **Proof.** Each run records its page loads, requests, bytes and seconds, and how many loads the audits would have
  made alone (`loads_saved`). Before an audit switches to the shared capture, its findings from a shared run must
  match its findings from its own run on our own sites.
- **Safe on a live site.** The browser is read-only (only GET and HEAD leave it), popups are closed, and all traffic
  goes through the public-only proxy the other audits use.
- **Where it is written:** outside git, default `~/zs-evidence/capture/<host>/<time>/`. A folder inside a git
  checkout is refused.

The browser script is `tools/fix-engine/preview-js/capture.mjs` (puppeteer-core, `npm ci` once in that folder).

Not yet done: the existing audits (AEO, security, accessibility) still fetch the site themselves. Moving each one
onto the shared capture is its own change, with the matching-findings proof above.

Tests (no browser needed): `python3 -m unittest discover -s tests -t .`
