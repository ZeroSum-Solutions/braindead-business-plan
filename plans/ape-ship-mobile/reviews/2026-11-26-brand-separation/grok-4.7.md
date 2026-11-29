Yes. The shell and the sample brand are the same recipe: black ground, warm off-white, one hot orange, condensed heavy caps. A viewer can read NIGHTSHIFT as the app.

## Collisions and fixes

**BLOCK · Voice home · Shell wallpaper.** The ground is a low-opacity NIGHTSHIFT wordmark, crescent, and “LATE NIGHTS EARLY MORNINGS,” full bleed behind “What are we building?” The customer logo is the app background. **Sample moves.** Ground is flat `#000000`. No user wordmark, moon, or headline on the shell, the island, or the dock.

**BLOCK · Voice home · Orb over the moon.** The silver orb sits on that crescent and reads as the NIGHTSHIFT moon made 3D. No screen shows the rocket or the helmet, so the moon is the only mark. **OS moves.** Island mark is the helmet, 16px, `#F8F7F3`, on every screen. A 6px `#FD5C0E` dot sits beside the label only while listening or thinking. Remove the plain orange rounded square. **Sample moves.** The crescent stays at cap-height inside content frames only.

**BLOCK · Grid · “BRAND” + wordmark.** “BRAND” is Anton 21px `#F4F4F4`, condensed caps, flush above the ultra-condensed NIGHTSHIFT lockup. It reads as the logo’s kicker. **OS moves.** Section labels (BRAND, SHELF, FOR YOU, TASKS, SCHEDULE) become Geist 11px, weight 500, `#6B727C`, tracking 0.16em, uppercase, in the chrome row, 20px above the frame. **Sample moves.** Wordmark and headlines leave ultra-condensed caps. Set them in Fraunces 560 (Newsreader 500 if Fraunces is missing), title case, `#F4EFE6`, crescent at cap-height. “Cold brew for night owls,” not “COLD BREW FOR NIGHT OWLS.”

**BLOCK · Grid · Two oranges.** The fifth swatch is `#F25D25`. OS orange is `#FD5C0E`, and the build already drifts to `#F68627`, `#EF7B10`, and `#F7931E`. At phone size those are one color, and the swatch sits on the same screen as the orange island icon. **Sample moves.** Palette becomes `#101010`, `#2D2D2A`, `#DBD5C9`, `#544F3F`, `#D5DDD8`. Delete `#F25D25`. Can, owl, moon, and black photography stay. **OS moves.** Every live orange snaps to `#FD5C0E`.

**BLOCK · Today · “TUE 25”.** Anton 52px `#F2EFE8` is a poster headline in the same genre and the same warm-white band as the wordmark and the cream swatch `#DBD5C9`. A Tuesday in condensed caps sounds like a NIGHTSHIFT drop. **OS moves.** Date is Geist Mono 44px, weight 400, `#F8F7F3`. “November” is Geist 13px `#A9AFB8`. Counts and money stay Geist Mono.

**BLOCK · Canvas · Orange printed on the poster.** The selection stroke `#F7931E` and the “390 × 844” badge sit on the NIGHTSHIFT artboard, so they look like a sticker in the ad. **OS moves.** Selection is 1.5px `#F8F7F3`. The badge is Geist Mono 10px `#F8F7F3` on `#121417`, 1px `#2C333C`, radius 999. Orange stays off artboards.

**WARN · All four · Anton labels vs NIGHTSHIFT headlines.** BRAND, SHELF, FOR YOU, TASKS, SCHEDULE (Anton 21px `#F4F4F4`) match the specimen, the three canvas posters, “WELCOME TO NIGHTSHIFT,” and “DESIGN AFTER DARK. BUILT TO LAST.” Same voice, two owners. **Both move**, as in the Grid fix above. Canvas pills (“Site hero · 390”, “Undo”, “Make the headline shorter”) and “Hold to pay” already use the right chrome voice. Headlines stay loud inside the frame after the face change.

**WARN · Grid, Today · Black photos on black cards.** The can tiles and the Post thumbnail are `#101010` photography on cards `#0D0D0D` on shell `#000000`. The product shot has no edge, so it becomes the card. **OS moves.** Each content frame gets a 1px `#2C333C` rim and an 8px mat `#121417`. OS cards use radius 28. User posters use radius 4. **Sample stays dark inside the mat.**

**WARN · Today · Orange task squares.** “Write the welcome email” and “Price the 12-pack” use orange rounded squares. The plan keeps orange on the orb, risk, and live state. Those squares will collide with any user orange in the same column. **OS moves.** Checks are 16px circles, 1.5px `#6B727C`, check glyph `#F8F7F3`. Thinking dots use `#FD5C0E` only, on the live pill.

**WARN · Grid · Island says “brand-guide.pdf”.** The status slot is speaking a customer file name. On Voice home that slot says “Ham · listening.” **OS moves.** Island copy is agent and activity only. The filename stays on the shelf card.

**WARN · Canvas · Clipped posters at the bezel.** Boards cut by the phone edge sit on the dot grid with no visible frame, so they read as shell texture. **OS moves.** Inactive boards get a 40% black mask. The active board keeps a full `#F8F7F3` frame, inset from the bezel.

**NIT · Grid · Founder-note tile.** The cream `#DBD5C9` tile with the black crescent is the one object that already reads as customer paper. Keep it. One light content surface on a black board is what stops the page becoming a single ink field.

## Separation rules

1. Shell ground, island, dock, and section labels carry OS state and the helmet. User wordmarks, photos, and marks render inside a content frame.
2. `#FD5C0E` is the live color: orb, listening, thinking, risk. Selection, badges, checks, links, and tabs are `#F8F7F3` or `#A9AFB8`.
3. A user brand may use orange inside a frame. If that orange is within hue 12° of `#FD5C0E`, selection and checks on that project switch to `#F8F7F3`. The orb keeps `#FD5C0E` on the dock.
4. OS condensed caps (Archivo narrow, or Anton while the width axis is missing) are chrome labels at 13px or below, `#6B727C`, and they do not sit on a user wordmark. The date is Geist Mono. If the user display face is also condensed caps, labels for that project switch to Geist 11px, weight 500, tracking 0.16em, `#6B727C`.
5. Content frames have a 1px `#2C333C` rim and an 8px `#121417` mat. OS cards are radius 28. User posters are radius 4 or sharper.
6. Chrome copy is Geist sentence case. Money, time, and counts are Geist Mono. User display type styles the inside of the frame.
7. The island names the agent and the activity. A file name, domain, or brand name stays in its card.
8. On a collision, restyle the user brand inside the frame. OS tokens stay: `#000000`, `#F8F7F3`, `#A9AFB8`, `#6B727C`, `#2C333C`, `#FD5C0E`, Geist, Geist Mono, helmet.

## Non-brand

No non-brand BLOCK. Inter in place of Geist, radius 6 in place of 16/28, and glass at blur 24 / `rgba(38,38,38,.72)` miss the spec. They do not break the task. Radius is already in the frame rule because it affects separation.