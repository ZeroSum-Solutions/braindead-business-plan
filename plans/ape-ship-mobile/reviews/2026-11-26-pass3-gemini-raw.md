12 findings (3 `BLOCK`, 7 `WARN`, 2 `NIT`). No orange-rule violations found on S8, S9, S10, or the pill tab bar.

---

### BLOCK

1. **`BLOCK` — S9, S10, Pill tab bar:** Unmasked scroll bleed slices list rows behind and between the floating composer and pill tab bar. On S9, row 4 (`6:00 PM · Email: launch teaser`) is bisected horizontally by the composer top edge (`6:00`, `P`, and `TO` jut past its corners). On S10, the `Week 4` section header is cut through by the composer (`W` and `4` peek past the left/right edges), and `First sponsor signed` with Deal's avatar reappears inside the `~12pt` transparent gap between the composer and the pill tab bar before being cropped by the pill bar.
   - **Fix:** Add a bottom scroll scrim behind the floating chrome on S8/S9/S10: a `48pt` vertical fade (`#0E0E0E00` → `#0E0E0E`) ending at the composer's top edge, backed by solid `#0E0E0E` from the composer midline to the screen bottom (`y = 844pt`, `~148pt` total coverage). Set scroll `contentInset.bottom` to `164pt` so the final row clears the composer cleanly.

2. **`BLOCK` — Pill tab bar (S1, S5, S8, S9, S10):** Active tab loses visual hierarchy to the adjacent brand disc, maps Plan screens to a Bell icon with a stuck unread dot, and duplicates Search. On S5/S8/S9/S10, slot 4 (Bell) uses a low-contrast `#2C2C2C` active disc sitting `~8pt` from slot 5's solid bright `#EAE8DC` `28pt` crescent disc, so slot 5 reads as the selected tab and the right half of the pill feels cramped. Keeping an unread dot on an active Bell icon and repeating the magnifying glass in both slot 2 and the top-right header of S8/S9/S10 breaks navigation clarity.
   - **Fix:** Replace the Bell glyph with a Plan/Calendar-list icon and clear unread dots on the active tab. Render inactive slot 5 as a `24pt` monochrome `#9A9A9A` crescent outline (solid `#EAE8DC` only when active) so the active `40×40pt` `#2E2E2E` disc + `#FFFFFF` icon wins cleanly. Use uniform `44pt` slot widths inside a `54pt`-tall pill (`7pt` vertical padding, `8pt` horizontal inset). Remove the duplicate top-right Search icon on S8/S9/S10 (or swap it to a filter/overflow control).

3. **`BLOCK` — S10 (Roadmap):** Completed `Week 1 · Brand` milestones overpower active `Week 2` work. Both done rows render solid `#FFFFFF` `22pt` filled checkmark circles—the highest-contrast shapes on the screen—next to dimmed `#6E6E6E` strikethrough titles, inverting hierarchy and clashing with S5's subtle `#9A9A9A` bare checkmark.
   - **Fix:** Replace the solid `#FFFFFF` discs on `Week 1` with S5's `16pt` bare `✓` stroke in `#6E6E6E` (or a `20pt` `#1E1E1E` disc with a `#9A9A9A` check) so active `Week 2 · Store · now` holds primary visual focus.

---

### WARN

4. **`WARN` — S9 (Calendar) vs S5 (Today):** Conflicting schedule data for the same day (`Thu 26 Nov`). S5 lists `Post "After dark"` at `9:00 PM` (`Reel · Instagram · tonight`) plus `10:30 AM Approve $240 ads`; S9 (`Thursday 26 · Today`) lists `Post: "After dark" reel` at `9:00 AM` (`Reel · Instagram + TikTok`) and omits `Approve $240 ads`.
   - **Fix:** Reconcile Today's agenda across S5 and S9 to one shared schedule (`9:00 PM`, matching platform metadata and title casing without ad-hoc colons).

5. **`WARN` — S9 (Calendar):** Dark `~18×18pt` grid thumbnails vanish into `#0E0E0E`, collide vertically, and contradict the header count. Near-black artwork on days `10`, `17`, `20`, `24`, and `28` has no border and reads as dark smudges. Day `26`'s `24pt` white Today disc nearly touches (`~1pt` gap) its thumbnail; day `30`'s thumbnail sits `~4pt` above the horizontal divider. The eyebrow states `14 POSTS PLANNED`, yet only `11` cells display thumbnails with no multi-post indicator.
   - **Fix:** Size grid thumbnails to `20×20pt` with `4pt` radius and a `1pt` `rgba(255,255,255,0.14)` border. Enforce uniform `50pt` calendar row height with a `4pt` gap below the `24pt` date circle and `12pt` bottom padding above the divider rule. Add a `9pt` Geist Mono `+1` badge (or `3pt` indicator dots) on multi-post days so visible count equals `14`.

6. **`WARN` — S8 (Tasks) & S10 (Roadmap):** Conflicting progress encodings across sibling tabs and a missing bar on S10's risk row. S8 wraps `2pt` progress rings tightly around ape avatars (where white arcs disappear against white helmets/fur on Reel, Loop, and Stock) while duplicating the exact percentage on the right. S10 uses horizontal `2pt` bars under the title for `Store theme live (70%)` and `6 products listed (30%)`, then drops the bar entirely on `Payments on (20%)` in favor of the orange `At risk` line, leaving `20%` orphaned.
   - **Fix:** Remove avatar progress rings on S8 and standardize on S10's `2pt` horizontal bar (`#FFFFFF` fill on `#262626` track, `6pt` below meta/title, `12pt` gap to right-aligned `11pt` mono percentage) across both S8 and S10. On S10's `Payments on`, keep the `2pt` `20%` bar in `#FD5C0E` with `6pt` spacing above `At risk · needs your Stripe login` (still one risk item).

7. **`WARN` — S8 (Tasks) & S10 (Roadmap):** Missing agent name on blocked rows and contradictory `2 OF 4` counter on S10. Every normal crew row on S8 opens its subtitle with the agent's name (`Forge ·`, `Reel ·`, `Loop ·`, `Stock ·`), whereas `Set up Stripe invoices` drops the agent name (`Blocked · needs your Stripe login`), and S10 switches wording to `At risk · needs your Stripe login` with no agent name. On S10, `Week 2 · Store · now` displays `2 OF 4` on the right despite containing `3` items with `0` complete (repeating `WEEK 2 OF 4` from the eyebrow), and mixes lowercase `now` into the section title.
   - **Fix:** Prepend the responsible agent's name on both blocked rows (`<Agent> · Blocked · needs your Stripe login`). On S10 `Week 2`, replace `2 OF 4` with `0 OF 3` (or move `NOW` to the right-aligned Geist Mono `11pt` `#FFFFFF` slot and title the left `Week 2 · Store`).

8. **`WARN` — S9 (Calendar) & S10 (Roadmap) vs S8 (Tasks):** Overloaded hollow-circle symbol creates a broken-avatar artifact on S9 and false interactivity on S10. S8 uses a `22pt` hollow circle on the left for interactive user checkboxes (`Yours`). S9 puts a `36pt` hollow circle in the avatar column for `2:00 PM · Film 3 clips (You)`, which reads as an unloaded image placeholder. S10 places a `22pt` hollow circle on the right edge for passive upcoming milestones (`Week 3`).
   - **Fix:** On S9 Row 2 (`You`), render a `36×36pt` user monogram/avatar badge (`#1E1E1E` fill, `1pt` `#3A3A3A` stroke, `13pt` `#FFFFFF` initials) matching the avatar column. On S10 `Week 3`, replace the `22pt` hollow circle with a `6pt` `#4A4A4A` status dot or muted `—`. Reserve `22pt` hollow circles exclusively for interactive checkboxes (`44×44pt` hit target) on S8.

9. **`WARN` — S8, S9, S10 vs S5:** Avatar scale shrinks on S10 and drill-down chevrons disappear on S8/S9. Avatars are `36×36pt` on S5, S8, and S9, then drop to `~28×28pt` on S10 without hierarchy justification. S5 anchors every actionable row with a trailing `>` chevron (`12pt` right of the `44×44pt` thumbnail), while S8 `Yours` and S9 Row 1 omit chevrons and push thumbnails flush to the `16pt` right margin.
   - **Fix:** Standardize row avatars to `36×36pt` across S8, S9, and S10 (`12pt` horizontal gap to text). Add a consistent `14pt` `#6E6E6E` `>` chevron (`12pt` gap after thumbnails/percentages, `16pt` right edge margin) on all tappable rows across S8, S9, and S10.

10. **`WARN` — S9 (Calendar):** Out-of-month dates drop below readable contrast and month pager controls miss iOS tap targets. Oct `26–31` and Dec `1–6` render around `#3C3C3C` on `#0E0E0E` (`~1.8:1`), dimmer than the `#6E6E6E` tertiary ink token, while `Nov 1` blurs visually into `Oct 31`. The `<` and `>` circular buttons measure `~32×32pt` with `~8pt` spacing, below Apple HIG `44×44pt` minimums.
    - **Fix:** Set out-of-month dates to `#4E4E4E` and past November dates (`1–25`) to `#808080` (`#FFFFFF` for `27–30`). Expand `<` and `>` hit areas to `44×44pt` (`36×36pt` visible `#1C1C1C` circle, `8pt` gap, vertically centered to `November`).

---

### NIT

11. **`NIT` — S8, S9, S10 vs S5:** Inconsistent page-header template and section count styling across the four plan tabs. S9 (`November`) and S10 (`Launch After Dark`) insert a `24pt` bold H1 below the Geist Mono `11pt` eyebrow, while S8 (like S5) omits an H1 and jumps directly to a `14pt` `#9A9A9A` section label; S8 (`3`, `6`) and S9 (`4`) also add `#6E6E6E` right-aligned counts absent on S5.
    - **Fix:** Normalize vertical rhythm (`16pt` below eyebrow, `20pt` above section headers, `12pt` below section headers) and use `#9A9A9A` Geist Mono `11pt` consistently for all right-aligned section counts/status tags (`3`, `6`, `4`, `DONE`, `DEC 1–7`).

12. **`NIT` — S8 (Tasks) & S9 (Calendar):** Near-black `44×44pt` thumbnails blend into the `#0E0E0E` ground. `Film: 3 clips, 20 s each`, `Shoot 4 can photos` (S8), and `Post: "After dark" reel` (S9) lose their outer silhouette against `#0E0E0E`, looking visually smaller than bright thumbnails (`Pick a logo route`).
    - **Fix:** Apply a `1pt` inset border (`rgba(255,255,255,0.10)`) and uniform `8pt` corner radius to all `44×44pt` row thumbnails on S8 and S9.
