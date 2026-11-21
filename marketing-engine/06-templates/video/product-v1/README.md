# product-v1: the product sales film template

`template.py` turns one scene spec into one HyperFrames HTML page at 1920x1080, 1080x1920 or 1080x1080. The
pipeline in `03-pipelines/product/` owns the plan, the renders, the checks and the packaging; this folder owns
how a scene looks.

## What a scene is

A kicker, a display headline with one italic accent word (`*word*`), a support line, a step counter, and a card
that recreates one real product state (inbox, thread, draft, approval, helpers, phone, or the close). The card is
drawn in our dark brand tokens, not the real light-blue UI. That is the "simplified" part, and the label says so
on every frame.

## Gates in the template

- `name_text()` and `price_text()` return NAME PENDING and PRICE PENDING unless the flag is literally `true`.
- No scene field that a template does not draw can reach a frame; the plan gate scans them anyway.
- 9:16 keeps every text box and the card inside the adopted safe-zone bands; 16:9 and 1:1 inside 90 percent.

## Commands

    bin/engine product build            render the three formats (scene segments are cached by content hash)
    bin/engine product revise           reviewer note -> v2 with unaffected scenes frame-identical
    bin/engine product swap-footage CLIP --kind phone    put phone footage behind the hook
    bin/engine product check            container, loudness, label, safe zone, v2 identity, planted name and price

## Changing the template

Edit `template.py`. Every scene hash changes, so the next build re-renders everything (about 2.5 minutes); run
`engine product jev` afterwards, because the Jev freshness check ties its verdict to the film hash.

## Rights

Fonts: Cormorant Garamond (stand-in for Lyondisplay App, a person must license it), Inter, Roboto Mono.
Music: `assets/audio/LICENCES.md`. Hook footage: broll-01 (Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d).
