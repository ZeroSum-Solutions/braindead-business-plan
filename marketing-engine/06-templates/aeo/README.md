# AEO page templates

- `answer-page.html` fills from `page.md` through `engine aeo build`. It is a content preview: the live site's own template wraps the same
  body and JSON-LD at publish time (Meagan approves publishing, ZAB-69). Colours here are neutral on purpose; the studio's
  site tokens apply on publish.
- `page-skeleton.md` is the strict source layout `engine aeo lint` checks (question headings, 40-60 word direct answer under each).
- `evidence-skeleton.md` and `claims-skeleton.md` show the evidence and claims file formats.
