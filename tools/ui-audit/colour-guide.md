# Colour guide

What the UI audit draws on when it talks about colour. Two kinds of entry:

- **Rules** have a standard behind them and are scored checks.
- **Ideas** are judgement. They appear in the audit as design opportunities, are never scored, and a designer
  decides. An idea that is a rule of thumb says so.

Version 0, 2026-12-16. To be extended with the team's own sources and the reference library of sites the team
judges good. Sources were read on the date above unless noted.

## Rules (scored)

### text-contrast
Text needs 4.5:1 against its background, or 3:1 when it is large (24 px and up, or about 19 px bold).
Source: WCAG 2.2, 1.4.3 Contrast (Minimum), https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

### non-text-contrast
The parts of a control that a visitor needs to see to use it (a button's edge, a field's border) need 3:1 against
what is next to them. Check: `button-blends-in`.
Source: WCAG 2.2, 1.4.11 Non-text Contrast, https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast

### not-colour-alone
Colour must not be the only thing that carries a meaning. A link in running text needs an underline or 3:1 against
the text around it. Checks: `links-look-like-text`, `alike-to-colour-blind`.
Source: WCAG 2.1, 1.4.1 Use of Color, https://www.w3.org/WAI/WCAG21/Understanding/use-of-color

### colour-blind-simulation
How the audit predicts what red-blind and green-blind visitors see: the dichromat simulation of Viénot, Brettel and
Mollon (1999), applied in linear RGB. It is a model of the two most common forms, not a test with real people.
Lightness contrast largely survives colour blindness, so the audit does not re-test text against its background; it
looks for pairs of accent colours whose difference is in hue alone.

## Ideas (design opportunities, not scored)

### one-accent
A palette has layers: neutrals carry most of the page, one accent marks what to do, semantic colours (success,
warning, danger) appear rarely. The most common failure is using the accent everywhere, so it stops meaning "act
here". Keep the accent to a couple of uses per screen.
Source: the team's own rule book, Mish `craft/color.md` (adapted from referodesign/refero_skill, MIT).

### sixty-thirty-ten
A heuristic for balance from interior design, widely used in UI: about 60% a dominant colour, 30% a secondary, 10%
an accent. It is a guideline with no research behind it, and good sites break it on purpose.
Sources: https://www.freecodecamp.org/news/the-60-30-10-rule-in-design/ and
https://uxplanet.org/the-60-30-10-rule-a-simple-way-to-creating-catchy-user-interfaces-e9e2cf957213

### unexpected-pop
The "unexpected red theory": adding something red, large or small, where it doesn't obviously belong makes a room
look better. Coined by Brooklyn interior designer Taylor Migliazzo Simon in a TikTok video in January 2024. Designers
disagree on whether it is new, and she treats it as a rule of thumb. For a site: one small element in a colour from
outside the palette can lift a flat, consistent one. Use it once; it is the surprise that works.
Sources: https://en.wikipedia.org/wiki/Unexpected_red_theory and
https://www.livingetc.com/news/unexpected-red-theory (secondary coverage; the video itself was not checked).

### avoid-pure-extremes
Pure black on pure white (or the reverse) is the strongest contrast a screen can show, and large areas of it are
tiring. Stepping both slightly toward grey keeps contrast far above the minimum.
Source: Mish `craft/color.md` (dark themes).

## Not in the guide yet
Colour harmony (which hues sit well together and why), temperature, how colour and photography work together,
colour in dark mode, and cultural meaning. These need the team's sources and the reference library.
