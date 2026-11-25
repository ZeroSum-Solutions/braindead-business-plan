"""Shared library for every pipeline of the ZS marketing engine (package ZAB-68 / P01).

Standard library only, Python 3.12. Import as `_lib` after putting `03-pipelines` on sys.path
(`bin/engine.py` does this; standalone scripts call `_lib.paths.bootstrap()` first).

Modules
  paths        engine root, folder map, sys.path bootstrap
  hashing      sha256 of files and canonical JSON
  atomic       staged atomic writes, publish after verification
  schema       the 24 data tables of SPEC 3.5 and row validation
  data         JSONL store: one writer lock, idempotency keys, torn-record quarantine, audit chain
  db           disposable SQLite index rebuilt from JSONL
  manifest     manifest.json writer and verifier, rights line
  assets       asset index (assets/INDEX.json and the assets table)
  envsafe      host allow/deny list and the cleaned child environment (every subprocess uses it)
  models       model adapter: host allow-list, banned model ids, clean child environment
  runlog       runs rows, slot-date idempotency, watermark
  budget       spend caps from 02-stack/budget.json and the spend table
  secrets_scan secret and card patterns
  versions     tool version probes shared by doctor and verify
"""

SCHEMA_VERSION = 1
