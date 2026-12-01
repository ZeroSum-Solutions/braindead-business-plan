# APE SHIP mobile — design system (measured from Savee)

Written 2026-11-26. **This file replaces PLAN.md §7 (Design system v0).** It also overrides the §11 bullets on
the 346 × 58 composer and the brand-separation palette. The Paper file (page "APE SHIP — Savee base") follows it.

Devin's calls (2026-11-26):
- The base is the Savee iOS app.
- "Stick to their same colors": the palette below is Savee's own neutrals.
- "You can keep white, but also bring in some color if its more dynamic or an accent" and "push the envelope": one Live accent (below), plus the island calendar and the portal roadmap.
- "We dont need two bars one right above the other": one bottom bar, which morphs into the agent chat.

Savee's name, logo, copy and images stay out of the product. Only measurements carry over.

## Sources

| Tag | Source | Accuracy |
|---|---|---|
| **T** | `projects/clones/savee-ios-clone/App/Stash/Sources/Design/Tokens.swift`: sampled from Mac/iPad captures with `tools/sample_rect.py` | exact for regular width |
| **M** | `savee-ios-clone/docs/research/MOTION.md`: Mac observation, plus constants derived from the shipped binary | exact value; call site sometimes inferred |
| **P** | iPhone Mirroring capture, 2026-11-26. Device 402 × 874 pt (screen rect 640 × 1392 px, aspect 0.4598); 1.592 px per pt | ±1 pt. **Provisional:** taken from 0.5-scale JPEGs, so re-measure when the phone is free |
| **D** | APE SHIP decision, no Savee source | — |

The Paper artboards are 390 × 844. P values are in points and are used as is; they are not scaled down.

## Colour (Savee palette, exact)

| Token | Hex | Use | Src |
|---|---|---|---|
| `ground` | `#0E0E0E` | page background, grid gaps | T |
| `splash` | `#0A0A0A` | launch screen | T |
| `card` | `#171717` | rows, cards, tile placeholder | T |
| `sheet` | `#1D1D1D` | sheets, popovers, the Ham sheet | T |
| `control` | `#161616` | round back button | T |
| `field` | `#2A2A2A` | text fields | T |
| `composer-field` | `#111111` | comment and ask field inside a sheet | T |
| `menu-hover` | `#242322` | highlighted menu row | T |
| `separator` | `#2E2E2E` | hairlines | T |
| `hairline-social` | `#222222` | separators inside sheets | T |
| `grabber` | `#5C5C5C` | sheet grabber | T |
| `stroke-idle` | `#434343` | unselected pill edge | T |
| `stroke-outline` | `#3A3A3A` | outlined button ("Following") | T |
| `pill-stroke` | white 16% | selected pill edge | T |
| `selected` | `#E5E5E5` | selected pill fill (text `#0E0E0E`), today marker, **listening state** | T |
| `ink` | `#FCFCFC` | primary text and icons | T |
| `ink-2` | `#9A9A9A` | secondary text | T |
| `ink-role` | `#A7A7A7` | role line under a name | T |
| `ink-rail` | `#A3A3A3` | unselected icons | T |
| `ink-muted` | `#8C8C8C` | counts, handles, empty states | T |
| `ink-3` | `#6E6E6E` | tertiary: timestamps, done items | T |
| `destructive` | `#FF453A` | delete, **risk and money approvals** ("Hold to pay"), blocked | T |
| `badge` | `#FF3B30` | unread badge | T |
| `cursor` | `#3964ED` | text cursor only | T |
| `glass-fill` | about `#363638`, translucent | tab pill over content; estimate only, sampled over photos | P |
| `glass-active` | about `#5D5E60` | active slot capsule inside the pill; estimate only | P |

**Orange `#FD5C0E` is retired from the OS** (D, from "stick to their same colors"):
- Listening and thinking use `selected` (white).
- Risk uses `destructive`.
- Ham's helmet light stays orange because it is part of the avatar render (content), not UI.
- To bring orange back as the only accent, change the two state tokens. Nothing else depends on it.

Colour comes from content (saves, crew avatars, brand assets), never from chrome. The one exception is the Live accent.

### Live accent (D, 2026-11-26)

| Token | Value | Use |
|---|---|---|
| `live` | `linear-gradient(135deg, #7B61FF, #3DD6F5, #FF7AD9)` | rings, progress fills, big-number text gradient |
| `live-solid` | `#8B7BFF` | marks under 8 pt: the now dot, a glow (`0 0 8px`) |

- Use it only for three things: an agent that is running now, Ham speaking, and the "now" marker on a timeline or calendar.
- Never on buttons, tabs, headers or static content. White (`selected`) stays the emphasis colour.
- Red (`destructive`) still means "needs you". The two never sit on the same element.
- One live element per screen gets the glow. Others use the flat ring.

### Contrast (WCAG 2.x, computed)

| Text | on `ground` #0E0E0E | on `card` #171717 | on `sheet` #1D1D1D | on `field` #2A2A2A | on glass ≈#363638 |
|---|---|---|---|---|---|
| `ink` #FCFCFC | 18.8 | 17.5 | 16.4 | 14.0 | 11.8 |
| `selected` #E5E5E5 | 15.3 | 14.2 | 13.4 | 11.4 | 9.6 |
| `ink-role` #A7A7A7 | 8.0 | 7.5 | 7.0 | 6.0 | 5.0 |
| `ink-rail` #A3A3A3 | 7.7 | 7.1 | 6.7 | 5.7 | 4.8 |
| `ink-2` #9A9A9A | 6.9 | 6.4 | 6.0 | 5.1 | 4.3 |
| `ink-muted` #8C8C8C | 5.7 | 5.3 | 5.0 | 4.3 | 3.6 |
| `ink-3` #6E6E6E | **3.8** | **3.5** | **3.3** | 2.8 | 2.4 |
| `grabber` #5C5C5C | 2.9 | 2.7 | 2.5 | — | — |
| `stroke-idle` #434343 | 1.95 | — | — | — | — |
| `destructive` #FF453A | 5.7 | 5.3 | 5.0 | 4.2 | 3.5 |
| `#0E0E0E` on `selected` | 15.3 | | | | |

Usage rules. These are Savee's values, kept unchanged, with limits on where each one goes:
- `ink-3` (#6E6E6E) fails AA for body text (3.8:1).
  - Use it only for non-essential text: timestamps, done items, mono tags at 13 px or larger.
  - Never use it on `field` or glass.
  - It passes the 3:1 bar for large text and UI components.
- Body and secondary text uses `ink-2` or brighter. Text on glass uses `ink` or `selected` only.
- `#3A3A3A` and darker are strokes, never text. Out-of-month calendar dates use `ink-3`, not #3A3A3A (that was Gemini pass-3 W10).

## Type

Savee sets everything in Inter Variable (T). APE SHIP keeps Savee's **sizes and weights**, but swaps the family to
**Geist** for UI and **Geist Mono** for time, money and counts. This keeps the §7 "No Inter" brand-separation call
(D); the metrics are close enough that the scale carries over.

| Style | Size / weight | Use | Src |
|---|---|---|---|
| `large-title` | 28 / 600 | profile name, screen title | T |
| `title` | 20 / 600 | sheet titles; screen titles on S8–S10 (were 22, now 20) | T |
| `sheet-row` | 17 / 500 | Create rows, big list rows | T |
| `body` | 15 / 400 | body, row titles | T |
| `body-medium` | 15 / 500 | names, row titles that lead | T |
| `handle` | 15 / 500 | @handles on cards | T |
| `pill` | 14 / 500 | category and filter pills, header tabs | T |
| `button` | 14 / 600 | Save, Follow, primary buttons | T |
| `menu-row` | 14 / 400 | menus | T |
| `caption` | 13 / 400 | counts, meta lines | T |
| `mono` | Geist Mono 12–13 / 500 | times, money, % and dates | D |

Letter-spacing 0 everywhere except mono caps (0.04em). Line-height 1.3 for body text and 1.15 for titles.
Still to measure on the phone (P): header tab size, weight and underline thickness; board card title and meta sizes.
Until then, use `pill` for the tabs and `body-medium`/`caption` for cards.

## Space, size, radius

| Token | Value | Src |
|---|---|---|
| grid gap | 6 (iPhone measured 5.3) | T, P |
| grid outer inset | 2 (iPhone measured 1.6) | T, P |
| grid top inset | 8 | T |
| tile corner | square 0 / **soft 6** (default) / round 14 | T |
| category pill | height 36, gap 6, leading 8 | T |
| search field | 44–50 high; open state lifts 4 pt; result panel gap 14, radius 20, rows 46 | T |
| sheet | radius 24 (sheets) or 28 (bottom cards); grabber 34 × 3 at 8 pt; rows 60; menu rows 36 | T |
| detail media | radius 18 | T |
| back button | 32 circle on `control` (tap target padded to 44) | T |
| people rows | 62 high, avatar 46 (40 in social sheets); profile avatar 72 | T |
| save pill | 53 × 34 | T |
| screen side padding for text | 16 | D |
| row avatars | 36 everywhere (S10 was 28; now 36) | D |
| min tap target | 44 × 44 (calendar pager was 32; pad it) | D |

## Bottom bar: one pill that morphs into Ham

This replaces the stacked composer and tab pill (§11 "One composer").

**State 1 — collapsed tab pill** (every screen except S6). Measured (P):
- Size and place: 246 × 50, radius 25, centred, bottom edge 25 pt above the screen bottom (top at y 769 on 844).
- Fill: dark glass (blur 24, `glass-fill`), with a 1 px white 10% top edge.
- Slots: five 44 × 44 slots at a 46.5 pt pitch. Icons are 22 pt line icons in `ink`.
- Active slot: a 48 × 38 capsule in `glass-active`.

Slots, left to right:
1. Home
2. **Ham.** Savee's search slot becomes the ask. It shows a 28 pt Ham avatar. Search moves into Ham ("find…").
3. Plus (Create)
4. Crew (inbox and approvals, with an unread `badge` dot only when count > 0)
5. Profile (monogram)

No other bottom chrome. Content scrolls under the pill. Bottom padding is 25 + 50 + 16 = 91 → **96**.

**State 2 — ask field.** Tap Ham, or start typing anywhere.
- The pill widens to 362 × 50 (14 pt side insets), radius 25, and lifts 4 pt (`searchPillFocusLift`).
- The tab icons fade out. Inside the bar: Ham avatar (28) · field "Ask Ham…" (`body`, `ink-2`) · mic (36 circle).
- Recent asks and suggestions open above it as a panel: radius 20, gap 14, rows 46, the Savee search-panel recipe.
- Motion: `spring(0.28, 0.62)`, Savee's SearchView spring.

**State 3 — Ham sheet** (S6).
- The field grows into a bottom card: `sheet` #1D1D1D, radius 28, grabber 34 × 3 at 8.
- The ask field docks at the card bottom in the same 362 × 50 frame and position as state 2, so the morph reads as one object.
- Listening: Ham's avatar ring and the mic turn `selected` white, and the waveform is white.
- Thinking: a white dot matrix.
- Close: drag down or tap the grabber. `easeOut 0.167` back to state 1.
- Open: `timingCurve(0.16, 1, 0.3, 1) 0.28`. This is the one place the app animates a sheet open, because the morph needs continuity; other sheets open instantly with no scrim, as Savee does.

## Motion (Savee, exact)

| Token | Value | Use | Src |
|---|---|---|---|
| `push` | spring 0.255 / 1.0 | open item or board (critically damped) | M observed |
| `back` | easeOut 0.2 | pop | T |
| tab switch | instant cut | bottom pill tabs | M observed |
| sheet open | instant, no scrim | Create, menus | M observed |
| `sheet-close` | easeOut 0.167 | sheet dismiss (opacity) | M observed |
| `detail-sheet` | timingCurve (0.16, 1, 0.3, 1) 0.28 | detail sheets; Ham sheet open | M derived |
| `search` | spring 0.28 / 0.62 | pill → ask field morph | M derived |
| `pager` | spring 0.42 / 0.92 | item pager | T |
| `profile-header` | spring 0.42 / 0.86 | profile header collapse | T |
| `layout` | spring 0.36 / 0.9 | grid re-flow, list moves | M decision |
| `tap` | spring 0.3 / 0.7 | press bounce | M decision |
| `state` / `fade` | easeOut 0.2 / 0.15 | state swaps / small fades | M decision |
| tab-bar springs | 0.30/0.88, 0.40/0.85, 0.34/0.90; curve (0.19, 1, 0.22, 1) 0.18 | pill active capsule slide | M derived (MainTabView) |
| `splash` | timingCurve (0.81, 0, 0.208, 1) 1.0, stagger 4/60 s | launch | M observed |

Reduce Motion: springs become `fade`. The morph becomes a cross-fade between states.

## Haptics

Savee's binary has 109 impact, 32 selection and 29 notification calls, with light/medium/heavy generators (M derived).
The per-action map is unknown, so this one follows iOS practice (D):
- **Light impact:** tap Save / approve, and a card landing.
- **Medium impact:** long-press menus and drag pick-up.
- **Selection:** tab change, segmented control, stepper, pager page.
- **Notification success or error:** results of save, create, delete, post and pay.
- **Hold-to-pay:** a ramp, then heavy impact.

## Island calendar (in-app header)

The calendar lives at the top of Today, under the Dynamic Island. It is drawn by the app, not by the island.

- **Open (C1):** a black (`#000000`) panel, full width, bottom radius 44, height 338. It reads as the island grown down.
  Content: `UPCOMING · 2 WEEKS` label, `LAUNCH DEC 14 →`, a 2 × 7 date grid (cells 50 × 44, numbers Geist Medium 17),
  then one "next up" row (44 thumb, radius 12) and a grabber. Today is a white 34 pt disc; under it a 5 pt `live-solid` dot.
  Event dots are white; a "needs you" day has a red dot. Past days use `ink-3`.
- **Collapsed (C2):** on scroll the panel shrinks to a 280 × 36 black pill 7 pt under the island: today disc, live dot,
  `NEXT DEC 1 · 14 POSTS`, chevron. Tap or pull down to open.
- **Motion:** open and close with `detail-sheet`; the panel morphs from the pill (matched geometry), not a slide.
  Reduce Motion: cross-fade.

## Live Activity (C3)

iOS lets an app draw into the Dynamic Island only through a Live Activity (ActivityKit), and only while the app is in the background.
One Live Activity per running build step:
- **Compact:** agent avatar with a `live` ring on the left, `70%` on the right.
- **Expanded (long-press):** avatar, step name, `BUILDING · ~2H LEFT`, big percent, a `live` progress bar, `NEXT …` and `● 1 NEEDS YOU`.
- **Lock screen:** glass card (`glass-fill`, blur 24), the launch name and day, a dot timeline (done, now with ring, needs-you red ring, next), step and percent.
- **Minimal:** a 37 pt black circle with a `live-solid` progress ring (shown when another app's activity shares the island).
- Expanded layout follows ActivityKit regions: avatar in `.leading`, percent in `.trailing` (both beside the camera), title, ETA, bar and footer in `.bottom`. No text crosses the camera.
- ETA uses `Text(timerInterval:countsDown:)` so it stays live without pushes. Lock screen background uses `.activityBackgroundTint` (custom blur is not available).
- Images are pre-cached in the App Group container; the push payload carries asset ids only.
- Updates come by push (ActivityKit push token). End it when the step finishes.

## iOS notes (Gemini audit, 2026-11-26)

- Mocks stay 390 × 844 to match the first ten screens. Build for 393 × 852 and 402 × 874 (59–62 pt top safe area);
  notched devices get the C1/C2 header without the island illusion.
- Open the island calendar by tap or in-content overscroll, never by a top-edge drag (that is Notification Center).
- The collapsed pill draws 36 pt high with a 44 pt hit area, 14 pt under the island.
- The pill and the open panel lead with the most urgent item (needs-you first, then now, then next).
- Mono HUD labels in shipping UI are 11 pt minimum; `ink-3` only at 13 pt and up.

## Roadmap: file of portals (R1, R2)

- **R1:** a vertical scroll of round-cornered image portals on a 2 pt spine at x 194. Done portals are 64 pt, grayscale, brightness 0.6.
  The now portal is 172 pt, radius 46, with a `live` ring and glow. Next portals are 80–96 pt. A "needs you" portal has a red ring.
  Labels alternate sides in Geist Mono 10 caps. The header holds one big number (day of 30, Geist SemiBold 64).
  A scrub strip at the bottom (Nov 17 → Dec 14) shows progress in white and the now marker in `live-solid`.
- **R2:** tap a portal and it grows to full bleed (matched geometry, `push` spring). A scrim keeps the lower 40% dark.
  HUD text sits on the image in Geist Mono 10; one readout (`70%`, Geist 96, white-to-`live` text gradient) and one line of body text.
  Two actions (Preview in `selected`, the blocker with a red outline) and the docked ask field. Drag down to close back into the portal.
- A horizontal version is an optional alternate only.

## Done check

The Paper screens use only the hex values above. The Live accent appears only on a running agent, Ham speaking, or the now marker. There is one bottom bar per screen. No body text uses `ink-3`.
Every value in the file has a source tag.

## Image corners (Devin, 2026-11-26)
- Gallery and masonry images have square corners (radius 0), as in the reference tile `square` corner. This covers feed tiles, the masonry peek and image overlays sitting on a tile.
- Cards that are not a gallery keep their radius: the vertical calendar and roadmap portals, the "needs you" deck card, sheets, pills and avatars.

## Gallery grid (Devin, 2026-11-26)
- Galleries are exactly 2 columns on the 390 pt screen, with no side padding. The outer image edges touch the screen edges.
- **Seam:** a 2 pt pure black (`#000000`) line between images, across and down. Columns are 194 + 2 + 194. Build it as `gap: 2` on a black gallery container, not as borders on tiles. Why 2 pt: 1 pt disappears on photos at @3x; 3 pt and more starts to read as a grid of cards. Pure black against the `#0E0E0E` page makes the seam read as a soft cut rather than a gap.
- Tiles keep their own heights (masonry), so the two columns end at different points. A gallery fills the screen down to the bottom edge; it never stops short above the tab bar.
- Board covers on S2 use the same seam: each cover is a 128 + 2 + 64 mosaic (side tiles 64 × 74), and the covers sit 2 pt apart.
- Text over a gallery sits on a floating glass card (radius 24, `#1D1D1DE6`, blur, 1 pt `#2E2E2E` border, 12 pt inset), never inside a tile.

## Top of the screen: full bleed (Devin, 2026-11-26)
- The whole screen is content. On gallery screens the images start at y 0 and scroll under the status bar and the top controls; there is no black band at the top.
- Only controls float there: the status bar, the island pill, and round buttons (back, search, share, more). No labels or dates sit on the images at the top.
- A soft top shade keeps the status bar readable: a 110–120 pt gradient from black at 65% to clear. It is not a bar and has no edge.
- Screens with a page header (S3 board, S2 brand) show the header at rest; once you scroll, the images pass under the floating buttons the same way.

## Push-the-envelope concepts (H1, T1, V1)
- **H1 Home "now stage":** one full-width deck card for the item that needs Devin ("YOURS · 1 OF 3", swipe for the next). Two actions: a dark outline button and the `selected` primary. Below it a crew strip of 56 pt rings ("CREW · 4 WORKING · 1 BLOCKED"); the flush masonry peeks under the tab bar.
- **T1 Tasks "crew race":** header "8 open" with "3 YOURS · 5 WITH CREW". A carousel of the tasks that are Devin's (290×210, radius 28), then a race: one lane per agent task, a 3 pt track, and the agent's 30 pt avatar riding at its percent. A blocked lane is red and says what it needs ("NEEDS YOUR LOGIN").
- **V1 Ham voice stage:** no tab bar. Ham's avatar (128 pt, `live` ring, aura behind). Devin's line in `ink-3`, Ham's reply in `ink-2` with the ask in white. A spend asks for approval on a card with the amount large and a hold-to-approve control. Waveform, then close / "TAP TO TALK OVER" / keyboard.
- **Live accent rule:** only the lead running agent (or Ham speaking) gets the `live` gradient ring and glow. Other running agents use white `#FCFCFC` rings; a blocked agent uses red.

## Home decision (Devin, 2026-11-26)
- **H1 "now stage" is the main Home** (tab slot 1). It replaces S1 Home.
- S1 (the plain masonry Home) is kept in Paper as an alternate only, renamed "S1 Home (alt, replaced by H1)". Do not build it.
- The full gallery is still reachable: scroll H1 past the crew strip and the flush 2-column masonry continues.
