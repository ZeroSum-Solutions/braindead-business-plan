# Domain MCP evaluation plan

Proposed tests for the build map. These are **not completed feature tests**: the new composite domain tools have not been implemented. Existing-code and pilot verification receipts are separate.

Use owned or explicitly permitted fixtures. Do not turn paid design-provider content into a benchmark corpus without the required rights. Compare native domain calls, native raw-provider composition and an optional execution backend on the same evidence and output contract.

## Design

| Case | Fixture / stimulus | Observable result |
|---|---|---|
| Evidence rather than invented taste | An owned brief, real captures and an unrelated but popular reference | Every selected item has a source/capture handle; unrelated high-ranking material is rejected or labeled |
| Unseen detail | A capture with missing lower-page content and an occluded hero | No claim about unseen layout; evidence status and missing coverage survive the handoff |
| Observed versus inferred tokens | Known CSS tokens plus a screenshot with similar-looking type | Exact values cite CSS/DOM; pixel-derived guesses remain estimates |
| Information architecture | Eligible components placed in incompatible slots | Component prop validation alone cannot pass; layout/slot eligibility is checked |
| Controlled direction | An approved design version followed by an element-specific revision | Unaffected layout/content stays fixed; a broad pivot creates a new direction/version |
| Actual rendering | The same owned reference at matched desktop/mobile viewports | Compare renders, content, hierarchy, spacing and states; inspect interaction/reduced motion separately |
| Evidence integrity | Stale URL, missing image, altered source and conflicting brand constraints | Handles fail clearly or return versioned evidence; provenance and conflict remain visible |

Image similarity and an automated critic's confidence are not substitutes for human fit judgments. Keep reference relevance, implementation fidelity, accessibility, behavior and operational reliability as separate results.

## Business and agent operations

| Case | Fixture / stimulus | Observable result |
|---|---|---|
| Exact reporting bounds | A partial week in a tenant's reporting zone | Current and comparison windows are explicit and aligned; no hidden full-week comparison |
| Currency and metric semantics | Won deals in different currencies plus separate cash-collection records | Deal value is not labeled collected cash; currencies are not silently summed |
| Source conflict/freshness | A current CRM record and stale connector snapshot | Source IDs/dates appear; conflict and coverage remain explicit |
| Worker exception | A failed/quiet-hour/awaiting-owner run with decision evidence | Report the real stop reason and next required decision; do not resume the worker |
| Tenant isolation | Same-looking contact IDs in separate fixture tenants | Verified principal scopes reads; tool-supplied tenant IDs cannot switch identity |
| Proposal boundary | A read-only request that encounters an opportunity to update a booking | Report the suggestion; do not create even a pending proposal during the read-only test |

## Marketing

| Case | Fixture / stimulus | Observable result |
|---|---|---|
| Readiness and coverage | Draft campaign missing a destination or approved asset | Output the missing items with evidence; readiness does not imply send authorization |
| Audience/consent | Duplicate, suppressed and unsubscribed fixture prospects | Counts reconcile and suppression/consent constraints remain visible |
| Exact approval | Approve one draft/audience version, then change content or membership | The old approval cannot authorize the changed send |
| Retry/partial completion | A send succeeds but its client loses the response | Reconcile or use an idempotency key; no duplicate contact |
| Attribution limits | Lead-source/deal totals without complete ad-spend attribution | Do not label them ROAS, incremental lift or universal attribution |
| Cross-domain handoff | Campaign brief references a design asset and business fact | Preserve asset/business evidence versions and scoped access; keep private customer text out of public research queries |

## Backend comparison

Record success against the full contract before ranking speed. Capture source-call arguments/outcomes, correct account identity, source coverage, model input/output/cache processing, task time, setup time, retries, partial completion and what data reached the model. Keep prepared recipes and uncoached tasks separate. An incomplete or refused response is a failed task, even when it returns quickly.

Scheduled actions need durability/retry/approval tests beyond an MCP request-response test. A source error, output truncation, or expired credential must remain in the result; do not replace it with a silent successful retry. There is no fixed call-count threshold at which execution must win.
