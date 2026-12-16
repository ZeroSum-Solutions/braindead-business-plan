# Accessibility audit and fix kit (ZAB-189)

Checks a site against WCAG 2.2 AA and writes a report, a manual checklist and a fix kit. Separate from the
AEO/SEO tools; packaging comes later.

```bash
python3 -m zs_a11y audit example.com [--pages 5] [--no-lighthouse] [--out DIR]
python3 -m zs_a11y rerender <out>/pages.json      # rebuild the markdown, no network
```

- **Pages:** the start page plus up to N same-site links (navigation first). A page that redirects to one already
  checked is counted once.
- **Checks:** our HTML checks (alt text, form labels, link and button names, page language and title, heading
  order, zoom blocked, iframe titles, autoplay, positive tabindex, duplicate ids, skip link, vague links) and
  Lighthouse's accessibility category (axe-core rules, including colour contrast; pinned `lighthouse@12.6.0`
  through npx, needs Chrome).
- **Keyboard run (ZAB-211):** each page's default view is used with the Tab key only (`fix-engine/preview-js/keyboard.mjs`).
  It records the tab order and checks: focus is visible (pictures of the element focused and unfocused, with moving
  pixels masked, plus a second witness from the computed styles; a failure must hold up twice), focus isn't fully
  hidden under fixed bars, no keyboard trap (open dialogs and sealed widgets such as human checks are excepted and
  listed for a hand check), no positive tabindex, and nothing with a click handler that Tab can't reach. Smooth
  scrolling is turned off in the test browser so positions are measured after the page stops moving. Nothing is
  typed or pressed besides Tab and Shift+Tab. Focus fixes are previewed with keyboard focus on the element.
- **Output:** `audit.md` (issues by severity with WCAG criteria, plus the keyboard, screen-reader, zoom and colour
  checklist a person must do), `fix-kit.md` (one fix per issue, who it affects, the platform note), JSON beside
  them. Written outside git: default `~/zs-evidence/a11y/clients/<host>/<date>/`.
- **Never** say "ADA compliant" or "lawsuit-proof"; automated checks find part of the problems. No overlay widgets.

Tests: `python3 -m unittest discover -s tests`.
