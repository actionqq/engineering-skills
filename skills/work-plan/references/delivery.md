# Delivery Units, Dependencies, and Migration

Use when work spans multiple verifiable units, parallel executors, or staged migrations.

## Define units as vertical slices

- Each unit states: observable deliverable, acceptance link, prerequisites, write boundary/paths (existing paths only—never invent paths to look concrete), and verification check.
- Prefer **vertical slices** (narrow working path through needed layers) over horizontal layers (all schemas → all services → all UI). Split preparatory work only when it creates a required seam or compatibility path.
- **De-risk highest-leverage assumptions first.** Among ready slices, run the slice that can disprove the riskiest assumption early. *Example:* for a resumable import committing per item, test a two-record run against the real store, interrupt after record 1 commits, resume, and verify both records exist once (a fake-store UI preview leaves recovery unproven; peak throughput needs its own load check).
- Size units for manageable context and clean verification—not fixed file counts or token quotas.

## Pick the lightest execution shape

| Work shape | Sufficient plan artifact |
|---|---|
| Clear small edit with bounded check | Execute directly when authorized (otherwise return a brief inline checklist); no plan doc |
| Several related steps in one session | Short checklist with outcomes and checks |
| Unit needing independent handoff, resumption, or context isolation | Standalone task brief (plan section, issue, or file) |
| Risky contract change, data migration, or cross-system rollout | Add compatibility, recovery, and integration gates |

## Write self-contained task briefs (for cold-start pickup)

A task brief is an execution contract for one unit, not a rewritten design doc:
- Include only: goal & acceptance, links to governing design sections + current revision/commit, exclusions, prerequisite release outputs, relevant code entrypoints, non-negotiable failure/cross-cutting constraints, and scoped checks.
- Do not paste full designs, production implementations, or full tests; keep short signatures/payloads only where prose is ambiguous.
- Elaborate ready units first; keep blocked later units as deliverable + blockers until prerequisites settle. Ensure overall integration acceptance has an explicit owner.

## Build honest dependencies and parallel isolation

- A dependency edge names the **release artifact** (agreed contract, merged interface, passing check)—not vague "done" or shared topic. Audit for cycles, fake serialization, and hidden shared mutable state.
- **Parallel write safety:** give concurrent writers disjoint files/branches/worktrees and name the integration owner. Two tasks editing separate files still require explicit integration if they touch the same interface. A read-then-write task claim is not a lock.

## Sequence wide refactors and migrations

- **Direct cutover:** when all internal callers and data can switch together, plan one wave that migrates callers, deletes the old path, and verifies integration.
- **Coexistence (`expand → migrate → verify → retire`):**
  1. Add the compatible new form alongside the old.
  2. Migrate bounded consumer groups with checks (keep coupled edits in one unit—or, if too large for one unit, sequence them on a shared integration branch with a final verification unit without promising green intermediate states).
  3. Confirm no required consumers still depend on the old form.
  4. Remove compatibility code and run integration checks.
- Distinguish code rollback from irreversible data changes (e.g., dual-write + restartable backfill + read switch before dropping old columns). Keep behavior changes, dependency inversion, and mass file moves separate enough to diagnose failures.

## Track real state and replan cleanly

- Base transitions on evidence (`implemented` = all unit scope coded; partial work stays `in-progress` with completed vs remaining scope listed; `verified` = acceptance ran and passed). Record blockers with the exact missing decision, artifact, or access.
- When design, code, or prerequisites change, reconcile stale briefs before execution (a brief never overrides its governing design), mark descoped units explicitly out-of-scope, drop obsolete edges, and keep unaffected progress intact. Unit checks never substitute for final shared integration checks.
