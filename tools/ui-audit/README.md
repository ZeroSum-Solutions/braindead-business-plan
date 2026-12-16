# UI audit

How a site looks and works for a person, and whether software acting for a person can use the same controls.
Part of the audit package. It reads a shared capture (`tools/capture`) and never fetches the site itself.

```bash
python3 -m zs_ui audit https://example.com/ --pages https://example.com/about     # captures, then audits
python3 -m zs_ui audit <capture folder>                                           # audits a capture that exists
```

- **Two readers.** Every check says who it matters to: visitors (`human`), software and agents (`agent`), or
  both. This audit is mostly the human view; the agent view covers whether controls have names, whether labels
  say what they do, and whether the page's outline and language can be read.
- **38 measured checks** in ten areas: screen sizes, the first screen, text, colour, consistency, finding your way,
  touch, forms, pictures, motion and sound. Each runs at the screen sizes it applies to (phone 390 px, tablet
  820 px, desktop 1440 px). Each names its source (`src` in `zs_ui/checks.py`): WCAG 2.2 criteria, platform
  guidance, readability practice, Nielsen's heuristics.
- **The result:** `audit.md` and `audit.json` in the capture's `ui/` folder. One score out of 100 with the reason,
  the five highlights, every finding (who it matters to, priority, points, why, the fix, where, examples with the
  element and screen size), then every check and its result.
- **Scoring:** 100 minus the points of each failing check (high 10, medium 5, low 2). A check counts once however
  many places fail it; the count and examples are in the finding.
- **Linked to the other audits.** A finding that is also an accessibility or AEO/SEO issue says so, so the same
  issue shows in each audit it belongs to and is fixed once.
- **Honest about its limits.**
  - A check that could not run is "Not checked", never "Passed".
  - A capture that lacks a page, a screen size or the layout data is refused, and nothing is scored.
  - What measurement cannot decide is listed under "What a person still has to look at": visual order, whether
    the look fits the business, text on pictures, states behind a click or hover, form errors, animation, and
    how it feels on a slow connection. These are not scored and not passed.
- **Not built yet:** the judged review of the screenshots (visual order, fit, the heuristics that need a
  person's eye), the states behind clicks and hovers, and this audit's page in the fix sprint review.

Tests (no browser needed): `python3 -m unittest discover -s tests -t .`
