# Fix engine (ZAB-196)

Turns audit findings (security, accessibility) into suggested changes, shows visible ones before and after, and
applies only what the owner approves. Nothing is a "must": every change starts as `proposed`.

```bash
python3 -m zs_fix plan --sec <sec audit dir> --a11y <a11y audit dir> --out <evidence>/fix/<site>/<date>/plan.json
python3 -m zs_fix preview plan.json          # live before/after screenshots -> preview/compare.html
python3 -m zs_fix show plan.json             # the suggestions as the owner reads them
python3 -m zs_fix review plan.json --sec <sec audit dir> --a11y <a11y audit dir>   # client review page -> review/index.html
python3 -m zs_fix report --ui <ui audit dir> --ux <ux audit dir> --out <dir>   # the page for audits with no fix plan yet
python3 -m zs_fix decide plan.json decisions.json                # the owner's choices from that page into the plan
python3 -m zs_fix approve plan.json --ids a11y-contrast-0,sec-headers   # or --all [--not-visual-only]
python3 -m zs_fix apply plan.json --site <site folder>
python3 -m zs_fix verify --before old/audit.json --after new/audit.json  # after redeploy + re-audit
```

- **Targets:** `site-files` and `headers` are applied here (HTML attribute edits that rewrite only the one tag,
  a `braindead-fixes.css` for style changes, vercel.json / `_headers` merged without overriding the site's own
  values, security.txt). `dns`, `registrar` and `platform` go to agent runbooks (ZAB-201, 202), `agent` to an agent
  task on the live site, `owner` to a plain guide (ZAB-199). An element the site's scripts generate is reported as
  "change the source", never guessed.
- **Grouping:** repeated elements become one suggestion (all 55 mug buttons, one rule per class and colour pair).
- **Contrast:** the closest shade of the same colour that passes; before suggesting a colour, the live element's
  real styles are read, and a faded element (opacity) gets "show it at full strength" when that keeps the brand
  colour and passes.
- **Previews:** `preview-js/shoot.mjs` (puppeteer-core 25.18.1, `npm ci` once; uses Playwright's headless shell or
  Chrome) loads the live page with its own scripts, applies the change in the page, and screenshots the changed
  element before and after at desktop and phone width. Elements that aren't on screen (hover-only, another view) are
  shown as a copy with their real font and colour on their real background. Spoken-name changes show a table of
  what screen readers say. All browser traffic goes through a local proxy that only connects to public addresses.
- **Client review page (ZAB-218):** security and accessibility as separate products. Each has an audit view (one
  score, a plain reason built from what works and what loses points, what we checked, hidden pages listed) and a fix
  sprint: every change shows the problem on the real site next to the suggested fix (a 640x240 shot of the element
  in its surroundings; changes nobody sees get a drawn now/suggested panel), sorted **Fix first / Should fix / Nice
  to have** with the points it's worth, and **Fix / Ignore** (owner steps: "I'll do this"; a third link asks for a
  different fix or help). Each card shows the score with and without the fix. Ignoring a scored security or
  accessibility item shows a warning first (security risk, legal risk; `safety` is reserved for audits that find a
  danger to people) and counts only after the owner confirms it; `decide` records it on the action. The page keeps choices in the browser; "Send my decisions" gives JSON for `decide`, which sets each action
  to approved (fix), rejected (ignore) or redesign (with the owner's note). `apply` only ever touches approved actions.
- Plans, previews and review pages are written outside git (the evidence store).

Tests: `python3 -m unittest discover -s tests`.
- **UI and UX audits on the same page (`report`).** `measured_product` turns an audit made of measured checks into a
  product: the score and its reason, the palette and design opportunities, the walkthrough table and the clips, every
  check by area, what a person still has to look at, and a fix sprint card per finding with the problem in plain
  words, a picture of the real page with the element marked (or the clip), the fix, the score impact, Fix / Ignore,
  and the audit's own risk warning where it has one. Audit results are shown to people as this page, never as
  markdown.
