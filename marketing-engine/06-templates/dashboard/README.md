# Dashboard template

`dashboard.template.html` is the shell for `engine learn dashboard`. It holds the style (brand tokens from
`05-brand/brand.json`, style origin-nature: canvas `#050505`, card `#0f0f0f`, accent `#847dff`, Inter, Cormorant Garamond, Roboto Mono)
and four placeholders: `/*__FONTS__*/` (the brand fonts, inlined as base64), `__TITLE__`, `__EYEBROW__`, `__LEDE__`, `__STAMP__`
and `<!--__BODY__-->`. The page loads nothing from the network and runs no script.

Order is fixed (BRIEF section 8): business measures first (paid pilots, accepted work, cash collected, booked calls, citations on
the 20 target prompts), then content learning, then the labelled rehearsal view, then production counts (capacity, not success).
A number that is not known reads "unavailable", never 0. Every figure is a `<span data-figure="id" data-value="...">` with a
SQL line in the "How figures are checked" table; `engine learn spotcheck` re-runs the SQL on `data/engine.sqlite` and compares.
