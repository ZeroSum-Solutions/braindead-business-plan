"""Intel pipeline (P03): watchlist outlier scan, hook harvest, signals, trends, keywords.

Package layout (import as `intel.<module>`; 03-pipelines is on sys.path)
  rules      pure logic: outlier score, hook classes, syndication collapse, trend promotion, rising keywords
  sanitize   remote text is evidence, never instructions: cleaning, injection flags, fenced prompt blocks
  sources    fetchers and parsers (YouTube RSS, transcripts, Hacker News, blog feeds, YouTube suggest)
  judge      model lanes: Jev (typed decisions), Claude (labels), Grok and Gemini (discovery), all logged
  runner     the daily run that writes data/*.jsonl and a manifest
  inbox      human drops (links, handles, thoughts) filed as typed rows or held for a person
  cli        `engine intel ...`
"""

VERSION = "intel-v1.0.0"
