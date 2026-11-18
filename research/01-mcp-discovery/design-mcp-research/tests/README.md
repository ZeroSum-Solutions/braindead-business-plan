# Tests and evidence

`test_research_pack.py` checks collection counts, complete caption-review coverage, caption hashes, timestamp proximity, archived primary-source hashes and exact paper quotation anchors. These are integrity checks, not proof that every source claim is true.

```bash
python3 -m unittest discover -s /Users/zero-suminc./Documents/Codex/2026-11-16/can-x20-2/outputs/design-mcp-research/tests -p test_research_pack.py
```

`domain-evaluation-plan.md` defines proposed design/business/marketing tests. Those composite tools are not implemented or certified by this document.

The canonical running Executor service is `/Users/zero-suminc./projects/services/executor-pilot`. Its committed source/test snapshot is in `implementation/` (commit `bb606fc`); `implementation-manifest.json` records every copied file hash. `executor-offline-results.txt` records 65 passing offline tests from the canonical service. The snapshot preserves the service layout and machine-specific configuration; live runs should use the canonical service. Do not run historical Refero/60fps benchmark scripts; their entry points are disabled. Live experiments require the local services and existing Vault entries. This research pack contains no credential values or full private memory traces.

The `zs-design` audit separately ran selected existing offline tests; see `../architecture/existing-system-verification.json`. The business audit was source-only and did not run production tests or access live records.
