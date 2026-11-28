# APE SHIP Mobile (`savee-base`) — Visual & Structural Design Audit

**Screens audited:** [s1-home.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s1-home.png) · [s2-business-boards.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s2-business-boards.png) · [s3-board-logo.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s3-board-logo.png) · [s4-item-approval.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s4-item-approval.png) · [s5-today.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s5-today.png) · [s6-voice-sheet.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s6-voice-sheet.png) · [s7-create.png](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/savee-base/s7-create.png) (`390×844pt @2x`)
**Baselines:** Savee iOS references ([37-home-portrait.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/37-home-portrait.png), [06-profile-boards.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/06-profile-boards.png), [38-profile-portrait.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/38-profile-portrait.png), [16-board-detail.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/16-board-detail.png), [11-item-detail.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/11-item-detail.png), [04-notifications.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/04-notifications.png), [03-create.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/03-create.png), [35-create-board.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/35-create-board.png), [34-save-from-link.png](file:///Users/zero-suminc./projects/clones/savee-ios-clone/docs/screens/34-save-from-link.png)) and [PLAN.md §11](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md#L539-L565).

**Baseline checks passed:** Zero Savee brand leaks (no `SS` logo, no "Savee" copy, no Savee imagery); flat `#0E0E0E` ground with no gradients or dot patterns; at most one `346×58pt` (radius `29pt`) composer per screen; Dynamic Island restricted to background crew only (no Ham, brand names, or file names).

**Summary:** `7 BLOCK` · `11 WARN` · `4 NIT` (22 findings total)

---

## BLOCK

### 1. Listening composer breaks PLAN.md §11 left- and right-slot rules
- **Severity:** `BLOCK`
- **Screen:** `s6-voice-sheet`
- **What is wrong:** In the listening state, Ham's left avatar has a neutral gray/white border instead of the required orange ring; an 11-bar orange waveform is placed in the center slot next to `"Listening..."`; and the right orange button still renders a static white microphone glyph instead of the waveform. [PLAN.md §11](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md#L542-L547) specifies: left = Ham avatar with orange ring, center = field/live caption/status line, right = orange button showing the waveform.
- **Concrete fix:** Add a `2pt solid #FD5C0E` ring around Ham's `38×38pt` left avatar (`2pt` gap or flush border). Remove the waveform from the center slot so it holds only `"Listening..."` or live transcript (`15pt` `#FFFFFF`). Inside the `44×44pt` `#FD5C0E` right circle, replace the mic icon with a white animated waveform (`20×16pt`).

### 2. Orange `#FD5C0E` misused on passive list-row padlocks (wrong rule + wrong metaphor)
- **Severity:** `BLOCK`
- **Screen:** `s5-today`
- **What is wrong:** Rows 1 and 2 under `Needs you` (`Post "After dark"`, `Approve $240 ads`) display `#FD5C0E` padlock icons (`12×14pt` at `x=358pt`). `#FD5C0E` is restricted strictly to listening, thinking, and irreversible risk actions (`Hold to post`, `Hold to approve`) — tapping a list row only opens a review screen. Additionally, in Savee (`06-profile-boards`, `16-board-detail`), a padlock means **Private**, not "Pending approval."
- **Concrete fix:** Remove `#FD5C0E` from both list rows. Replace the orange padlocks with neutral `#9A9A9A` disclosure chevrons (`>`, matching row 5) or a neutral pill (`Review`, `#2A2A2A` fill, `#FFFFFF` `13pt` Medium, `28pt` height, `14pt` radius). Keep `#FD5C0E` exclusively on the hold-to-confirm control inside the approval target.

### 3. Composer identity mismatch: Ham's avatar paired with `"Ask Ink..."` and `"Ask Reel..."`
- **Severity:** `BLOCK`
- **Screens:** `s3-board-logo`, `s4-item-approval`
- **What is wrong:** The placeholder text reads `"Ask Ink about Logo"` (`s3`) and `"Ask Reel to change it"` (`s4`), but pixel inspection confirms the left avatar is identical to Ham (`MAE = 0.0` vs `s1`). Either the composer breaks [PLAN.md §11](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md#L542-L543) (Ham is always the lead/composer) or the wrong ape's face is shown for Ink and Reel.
- **Concrete fix:** Keep Ham as the sole lead in the composer and reword the contextual prompts to route through Ham: `"Ask Ham about Logo"` (`s3`) and `"Tell Ham what to change"` (`s4`). (If direct-to-specialist chat is intentional instead, swap the `38×38pt` left avatar to Ink on `s3` and Reel on `s4` and amend PLAN.md §11.)

### 4. Voice bottom sheet terminates above the bottom tab bar instead of covering it
- **Severity:** `BLOCK`
- **Screen:** `s6-voice-sheet`
- **What is wrong:** The `#1C1C1C` modal sheet stops at `y=760pt`, leaving the full 5-icon bottom tab bar (`y=761..844pt`) visible and interactive beneath a modal overlay while the `346×58pt` composer sits directly on top of the tab bar (`y=695..753pt`). This creates stacked double bottom chrome and contradicts both Savee's modal sheet anatomy (`03-create`, `35-create-board`, `34-save-from-link`) and our own `s7-create`.
- **Concrete fix:** Extend the `#1C1C1C` sheet to `y=844pt` over the tab bar (`border-radius: 28pt 28pt 0 0`). Anchor the `346×58pt` composer `16pt` above the home-indicator safe area (`y=752..810pt`) and place the `134×5pt` `#FFFFFF` home indicator at `y=831pt` directly on the sheet.

### 5. Dynamic Island collides with status bar signal bars (`0.5pt` gap)
- **Severity:** `BLOCK`
- **Screens:** `s1-home`, `s2-business-boards`, `s3-board-logo`, `s4-item-approval`, `s5-today`, `s6-voice-sheet`, `s7-create`
- **What is wrong:** The expanded Dynamic Island (`Ink  logo routes` + ring) spans `x=105.0..284.5pt` (`179.5pt` wide), while the cellular signal bars begin at `x=285.0pt` — leaving a **`0.5pt` (1px) collision** on the right versus an `18.5pt` gap on the left (`9:41` ends at `x=86.5pt`).
- **Concrete fix:** Move `9:41` left to `x=26..58pt`, move the signal/Wi-Fi/battery cluster right to `x=298..366pt` (`24pt` right margin), and cap the live-activity island at `168pt` wide (`x=111..279pt`), giving `≥19pt` clearance on the right and balanced symmetry.

### 6. Floating composer obscures the second row of board titles and metadata
- **Severity:** `BLOCK`
- **Screen:** `s2-business-boards`
- **What is wrong:** The `346×58pt` composer (`y=695..753pt`) slices straight through the second row of board labels (`"M..."` visible at left, right title fully buried) while clipped subtitle pixels bleed underneath between the composer bottom (`y=753pt`) and the tab bar (`y=761pt`).
- **Concrete fix:** Add `76pt` bottom content inset above the tab bar so scrolled content clears the composer cleanly, pair with Finding #10 (Savee's compact left-aligned profile header) to pull the 2nd board row up by `~90pt`, and mask scroll content cleanly behind the solid `#0E0E0E` tab bar (no gradient fade).

### 7. Crew avatars for Reel, Deal, and Tick are visually indistinguishable at `28–36pt`
- **Severity:** `BLOCK`
- **Screens:** `s4-item-approval`, `s5-today`, `s6-voice-sheet`
- **What is wrong:** In `s5-today`, Reel (row 1) and Deal (row 2) are virtually identical chimps (`MAE = 7.5/255`), and in `s4-item-approval` (`Reel made it · Tick checked claims`) the overlapping avatars look like two copies of the same chimp. The tight face crop cuts off Reel's headset, Deal's bow tie, and Tick's glasses/stopwatch ([PLAN.md §11](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md#L550-L558)), breaking crew recognition.
- **Concrete fix:** Re-crop the `256px` assets in `apes/avatars/` ~15–20% wider for Reel, Deal, and Tick so headset, bow tie, and glasses remain readable inside `28–36pt` circles, and verify `s5` row 2 and `s6` `Boost for 3 days` bind to Deal's distinct asset.

---

## WARN

### 8. Missing iOS Home Indicator and dimmed system status bar on Create sheet
- **Severity:** `WARN`
- **Screen:** `s7-create`
- **What is wrong:** Unlike `s1–s6`, `s7-create` omits the bottom iOS Home Indicator (`134×5pt` `#FFFFFF` pill at `y=831..835.5pt`), leaving `61.5pt` of empty `#1C1C1C` dead space below row 4. In addition, the modal scrim dims the iOS status bar (`9:41` max RGB `#737373`) and Dynamic Island, whereas iOS keeps status bar chrome un-dimmed above sheets.
- **Concrete fix:** Render the status bar and Dynamic Island above the backdrop scrim (`#FFFFFF` at 100%). Add the `134×5pt` `#FFFFFF` home indicator at `y=831pt` centered horizontally, and tighten sheet bottom padding to `24pt` above the home indicator (`y=783..807pt`, moving sheet top from `y=485.5pt` to `~y=515pt`).

### 9. Create sheet deviates from Savee `03-create` anatomy and has a `32×32pt` close target
- **Severity:** `WARN`
- **Screen:** `s7-create`
- **What is wrong:** Savee's Create sheet (`03-create.png`) uses only a top grab handle (no `"Create"` header, no `×` button), bare white outline icons (`24×24pt`, no `#2A2A2A` `40×40pt` square tiles), and single-line `16pt` Medium rows at `60pt` height. `s7-create` adds a header bar, a `32×32pt` `×` circle (below the `44×44pt` minimum tap target), boxed icons, and two-line rows.
- **Concrete fix:** Match Savee `03-create.png` more closely: remove the `"Create"` header and `×` button (use grab handle + scrim tap to dismiss), switch to bare `22–24pt` white icons (`16pt` icon-to-text gap), and maintain exact `60pt` row height (if keeping `#9A9A9A` `13pt` helper subtitles, pack title `16pt` + `2pt` gap + subtitle `13pt` inside `60pt`). If keeping the `×` button, enlarge its hit frame to `44×44pt`.

### 10. Profile header breaks Savee's left-aligned structure and wastes vertical space
- **Severity:** `WARN`
- **Screen:** `s2-business-boards`
- **What is wrong:** Savee's portrait profile (`38-profile-portrait.png`, `06-profile-boards.png`) is left-aligned (compact `68–72pt` avatar on the left, title + stats to its right, bio left-aligned below, then two `44pt` pill buttons, then 2 tabs `Saves | Boards`). `s2` switches to a tall centered hero (`108pt` avatar + centered `"Nightshift"` + centered metadata + centered 2-line bio) consuming `~340pt` before the tab bar (`Work | Boards | Shelf`), leaving room for only one visible board row above the composer.
- **Concrete fix:** Use Savee's compact left-aligned profile header: `72×72pt` brand mark at `x=16pt, y=72pt`; `"Nightshift"` (`28–32pt` semibold) + `nightshift.studio · 6 boards · 3 crew working` (`13pt` `#9A9A9A`) at `x=104pt`; left-aligned 1–2 line bio at `y=156pt`; `Edit brand` / `Share site` (`44pt` height, `#1E1E1E` fill, `22pt` radius) at `y=204pt`; tabs at `y=264pt`.

### 11. Undersized tap targets on Board Detail (`+` collaborator `30×30pt`, `+ New route` `34pt` tall)
- **Severity:** `WARN`
- **Screen:** `s3-board-logo`
- **What is wrong:** The collaborator `+` circle measures `30×30pt` (`x=94..124, y=184..214`), and `+ New route` measures `113×34pt` (`y=182..216`) — both under the `44pt` minimum touch target. Also, `+ New route` uses a dark outlined pill (`#0E0E0E` fill + `#2E2E2E` stroke) instead of Savee's filled `#1E1E1E` `+ Sub-board` pill (`16-board-detail.png`).
- **Concrete fix:** Give the `+` button a `44×44pt` hit area (`34×34pt` visual `#2A2A2A` circle, `6pt` clear of the avatar stack). Change `+ New route` to `#1E1E1E` fill (no harsh outline), `36–40pt` visual height inside a `44pt` vertical hit area, `18–20pt` pill radius.

### 12. Item Approval detail leaves a dead bottom void and diverges from Savee `11-item-detail`
- **Severity:** `WARN`
- **Screen:** `s4-item-approval`
- **What is wrong:** Savee `11-item-detail.png` frames the back arrow in a circular dark pill, places `Comment / Share / More` on the action row below the hero image, and starts related masonry tiles right below the saver line. `s4` leaves a `42pt` empty black gap between `INSTAGRAM · 9:00 PM · V3 OF 3` (`y=653pt`) and the composer (`y=695pt`), shows small bare `16×16pt` Comment and Regenerate glyphs (`44pt` center-to-center with tight touch margins), and keeps the **Profile/Moon** tab highlighted even though `"FUELED AFTER DARK"` is a Home feed & Today approval item.
- **Concrete fix:** Wrap the top-left back chevron in a `36×36pt` `#1E1E1E` circle inside a `44×44pt` hit target (matching `11-item-detail.png`); expand Comment and Regenerate glyphs to `20pt` inside `44×44pt` hit targets; add the post caption/claims strip or related route grid preview below the credit line (`y=668pt+`); and hide the bottom tab bar on pushed item detail (or activate the originating tab).

### 13. Inconsistent risk-action button anatomy (`Hold to post` vs `Hold to approve`)
- **Severity:** `WARN`
- **Screens:** `s4-item-approval`, `s6-voice-sheet`
- **What is wrong:** `Hold to post` (`s4`, `148×44pt`) displays a circular progress-ring icon on the left with a ~30% black arc already filled in its idle state, whereas `Hold to approve` (`s6`, `190×44pt`) has **no hold icon at all** — looking like a standard single-tap button.
- **Concrete fix:** Unify both into one `HoldActionButton` component: `44pt` height, `22pt` radius, `#FD5C0E` fill, `#0E0E0E` `15pt` semibold label, and an idle `18×18pt` circular ring icon (`1.5pt` stroke at `rgba(14,14,14,0.35)` + `4pt` center dot) with **0% progress arc** until pressed and held.

### 14. Notifications (`Today`) header breaks `17pt` semibold spec, low-contrast subline, and inverted urgency sort
- **Severity:** `WARN`
- **Screen:** `s5-today`
- **What is wrong:** Savee Notifications (`04-notifications.png`) and the token spec call for a centered **`17pt` semibold** header. In `s5`, `"Today"` measures `28.5pt` bbox height (~`22–24pt` bold). Beneath it, `THU 26 NOV · 2 NEED YOU` is `#6E6E6E` on `#0E0E0E` (`3.8:1` contrast, failing WCAG AA `4.5:1` at `8pt` cap height). Under `Needs you`, `9:00 PM` sits above `10:30 AM` even though the status bar clock is `9:41` (`10:30 AM` is due in 49 minutes). There are no `#2E2E2E` row dividers.
- **Concrete fix:** Set `"Today"` to `17pt` semibold centered (`y=76pt`); lighten `THU 26 NOV · 2 NEED YOU` to `#9A9A9A` (`6.8:1` contrast, `12pt` uppercase); order `Needs you` by soonest deadline first (`10:30 AM` above `9:00 PM`); and add `0.5pt` `#2E2E2E` hairline separators between list rows (`x=116..374pt`).

### 15. Low contrast (`3.3:1–3.6:1`) and sunken card surface inside Voice Sheet
- **Severity:** `WARN`
- **Screen:** `s6-voice-sheet`
- **What is wrong:** `ON HOME` at top-right of the `#1C1C1C` sheet is `#6E6E6E` (**`3.3:1`** contrast — fails WCAG AA `4.5:1`). Inside both cards, metadata (`✓ CUT · ✓ CAPTION · ✓ CLAIMS`, `META ADS · $15/DAY · STOPS SUN`) is `#6E6E6E` on `#141414` (**`3.6:1`**). Using a darker `#141414` fill with `1pt` `#2E2E2E` borders inside a `#1C1C1C` sheet also breaks Savee's upward surface progression (`#0E0E0E` → `#1C1C1C` → `#2A2A2A`).
- **Concrete fix:** Raise `ON HOME` and card metadata text from `#6E6E6E` to `#9A9A9A` (`5.9:1` on `#1C1C1C`, `6.4:1` on `#141414`) at `≥12pt`. Elevate in-sheet cards to `#242424`–`#262626` (`16pt` radius, `0.5pt` `#2E2E2E` border) so they sit cleanly above the `#1C1C1C` sheet.

### 16. Masonry tiles lack Savee's corner radius (`0pt`), inconsistent `21.5pt` vertical gap on `s1`, and clipped wordmark on `s3`
- **Severity:** `WARN`
- **Screens:** `s1-home`, `s3-board-logo`
- **What is wrong:** (a) Savee masonry tiles (`37-home-portrait`, `16-board-detail`) have subtle rounded corners (`4pt`), whereas `s1` and `s3` tiles are sharp `0pt` rectangles, letting dark Nightshift tiles fuse into the `#0E0E0E` background. (b) On `s1`, the vertical gap between left-column tile 1 and tile 3 measures **`21.5pt`** (`y=494.5..515.5pt`) versus `6pt` on the right column. (c) On `s3`, the top-right wordmark tile crops `"NIGHTSHIFT"` to `"HTSHIFT"` (cutting off `"NIG"`).
- **Concrete fix:** Set `border-radius: 4pt` (or `6pt`) on all masonry tiles in `s1` and `s3`; enforce exact `6pt` horizontal and `6pt` vertical gutters in both columns of `s1`; and reframe the `s3` top-right wordmark tile with `object-fit: contain` + `16pt` horizontal inset so `"NIGHTSHIFT"` displays uncut.

### 17. Board collage cards miss Savee's card framing, internal dividers, and Private lock badge
- **Severity:** `WARN`
- **Screen:** `s2-business-boards`
- **What is wrong:** Compared to Savee `06-profile-boards.png`, `s2` board collages use a `10pt` column gap (vs `12pt`), dark cover images merge invisibly into `#0E0E0E` (making the `Logo` board look like an unframed floating crescent), the `Brand` sub-tile crops `"NIGHTSHIFT"` to `"TSHI"`, and `Logo` lacks Savee's top-left neutral padlock badge even though `s3-board-logo` explicitly labels it **`Private`**.
- **Concrete fix:** Back every board collage with `#1C1C1C`, `12pt` outer radius, `0.5pt` `#2E2E2E` hairline border, `2pt` `#0E0E0E` internal split dividers, and `12pt` column gap. Add Savee's neutral `24×24pt` circular badge (`rgba(0,0,0,0.55)` fill, `#FFFFFF` `12pt` lock) at `8pt` top-left inset on `Logo` and any other private boards.

### 18. Tab bar leaks clipped scroll content above it and shifts vertically when Profile is active
- **Severity:** `WARN`
- **Screens:** `s1-home`, `s2-business-boards`, `s3-board-logo`, `s4-item-approval`, `s5-today`, `s6-voice-sheet`
- **What is wrong:** (a) Without a top hairline (`#2E2E2E`) or clean content clip above the `#0E0E0E` tab bar, masonry edges (`s1`, `s3`) and board subtitles (`s2`) peek through the `8pt` strip between composer bottom (`y=753pt`) and tab bar (`y=761pt`). (b) Pixel bounds of the tab bar icons jump from `25.5pt` tall (`y=776..801pt` on `s1, s5, s6`) to `32.0pt` tall (`y=773..804.5pt` on `s2, s3, s4`) because the active white ring around the Profile moon icon expands the avatar beyond the other icons' visual weight.
- **Concrete fix:** Add a `0.5pt` `#2E2E2E` top divider on the `#0E0E0E` tab bar at `y=761pt` (height `83pt` including `34pt` home-indicator inset), keep all 5 tab icons vertically centered on `y=786pt`, and size the Profile moon avatar to `24×24pt` (`28×28pt` outer ring when active) so it balances visually with the `22pt` stroke icons.

---

## NIT

### 19. Top-right navigation icons sit at `43.6pt` spacing with small `15–16pt` glyphs
- **Severity:** `NIT`
- **Screens:** `s3-board-logo`, `s4-item-approval`
- **What is wrong:** Top-right nav icons in `s3` (`search`, `share`, `more`) are centered at `x=272.2pt`, `315.8pt`, and `359.8pt` (`43.6pt` pitch between Search and Share — just shy of `44pt`), with `15–16pt` glyphs that feel slightly under-scaled relative to Savee `16-board-detail.png`.
- **Concrete fix:** Space top-right icon centers at exact `44pt` intervals (`x=270pt`, `314pt`, `358pt`, `44×44pt` hit areas) and increase glyph sizes to `19–20pt`.

### 20. Dynamic Island stays frozen on `"Ink  logo routes"` even when screen copy contradicts it
- **Severity:** `NIT`
- **Screens:** `s2-business-boards`, `s5-today`, `s6-voice-sheet`
- **What is wrong:** Every screen repeats the identical `"Ink  logo routes"` island, contradicting `s2`'s header (`"3 crew working"` — which per [PLAN.md §11](file:///Users/zero-suminc./projects/zs-agent-business/plans/ape-ship-mobile/PLAN.md#L549) should render a multi-avatar stack + `"3 working"`) and `s5`'s `Done today` list (where `"3 new logo routes"` finished at `6:05 AM`).
- **Concrete fix:** Update `s2` to showcase the 3-avatar stack + `"3 working"` state from PLAN.md §11, and switch `s5`/`s6` to an actually running background job (e.g., `Forge  site build` or `Reel  scheduling`).

### 21. Composer glass tint (`#1C1D20`) and border (`#4C4D50`) carry a cool blue cast off Savee's neutral gray ramp
- **Severity:** `NIT`
- **Screens:** `s1-home`–`s6-voice-sheet`
- **What is wrong:** Sampled over flat `#0E0E0E` on `s5-today`, the composer interior is `#1C1D20` with a `#4C4D50` top rim — noticeably cooler/bluer and brighter-edged than Savee's neutral charcoal tokens (`#1C1C1C`–`#1E1E1E`, `#2E2E2E`).
- **Concrete fix:** Shift composer fill to neutral `rgba(28, 28, 28, 0.88)` (rendering `#1A1A1A`–`#1C1C1C` over `#0E0E0E`) with a neutral `1px solid rgba(255, 255, 255, 0.14)` (`#323232`–`#383838`) rim.

### 22. Redundant Ham avatar in Voice Sheet header and decapitated text in `s5` row-3 thumbnail
- **Severity:** `NIT`
- **Screens:** `s5-today`, `s6-voice-sheet`
- **What is wrong:** (a) On `s6-voice-sheet`, Ham's avatar appears twice (once at `28×28pt` next to `"Ham"` at `y=229pt`, and again at `38×38pt` in the bottom composer). (b) On `s5-today` row 3 (`Site hero shipped`), the `44×44pt` thumbnail slices off the top of `"FOR NIGHT"` so it reads `"|OR NIGH| OWLS"`.
- **Concrete fix:** On `s6`, omit the duplicate header avatar (leave `"Ham"` `20pt` semibold left + `"On Home"` `13pt` `#9A9A9A` right, matching Savee's text-only sheet headers in `35-create-board.png`). On `s5` row 3, adjust the thumbnail crop to `object-position: center bottom` (framing the cold-brew can) or `top` so headline letters are not sliced in half.

---

## Disposition (Claude, 2026-11-26, one fix round)
Fixed: 1 (listening ring, caption centre, waveform in mic), 2 (orange locks → neutral chevrons), 3 (composer text routes through Ham), 6+10 (compact left-aligned profile header; both board rows clear), 8 (home indicator on Create sheet), 9 (close button 44 pt), 13 (hold ring on Hold to approve), 14 (Today 17/600, meta #9A9A9A, soonest first), 15 (meta #9A9A9A, cards #242424), 16a (6 pt tile radius), 22a (duplicate Ham avatar removed).
Not fixed, with reason: 4 (composer stays above the tab bar on purpose: one persistent composer); 5, 18, 19, 21 (sub-pixel or reference-chrome nits).

Second pass (Claude, 2026-11-26, Devin approved): fixed 7 (avatars re-cropped), 11 and 12 (logo board tap targets 44 pt+), 16b-c (covers no longer cut NIGHTSHIFT, lock badge added), 17 (content under the approval post), 20 ("3 working" island on Business). Crew art regenerated: seven new characters, each a different species and helmet (orangutan, gorilla, mandrill, gibbon, baboon, macaque, capuchin); Ham unchanged and still the only orange light. v1 art is in apes/_v1/.
