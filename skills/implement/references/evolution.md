# Migration and Recovery

Use when changes carry existing data forward, evolve published contracts, or run mixed component versions. If all internal callers can switch in one wave and stored data stays valid, migrate callers and delete the old interface in the same change.

## Plan the transition and retirement

- Inspect current readers, writers, schema tooling, startup config, and deployment constraints; map every old/new version pair that can coexist (including rollback after new writes).
- Use `expand → backfill → switch consumers → retire` when coexistence is required; use a coordinated offline cutover when downtime is explicitly approved. Separate deploying code from enabling new behavior where it eases recovery.
- Keep compatibility layers only until an observable retirement condition is met.
- **Verify real consumer usage before retiring.** For closed callers, check references, builds, and deployed versions. For independent clients, match observation windows to execution cadence (a quiet week misses a monthly export)—confirm migration or record the gap. If policy retires by deadline despite active callers, state who breaks and what usage evidence shows.

## Make data movement restartable

- Specify value mappings and invariants (identity, null/default semantics, uniqueness, references). Detect ambiguous or invalid rows before normalizing—row counts alone never prove value integrity.
- **Atomic vs batched:** for single-transaction transforms, verify failure rollback and safe rerun. For batched backfills, define deterministic boundaries, never advance checkpoints past uncommitted writes, and plan how late updates/conflicts are captured if writers stay active.
- Check real storage cost (locks, transaction size, index builds, disk growth). Empty-DB tests do not validate populated datasets.

## Rehearse failure and recovery

- Test on disposable representative data using real storage semantics: normal transition, interrupted restart, repeated rerun, concurrent writes (if supported), startup config, and both old/new readers.
- **Separate code rollback from data reversal.** When old code cannot read new data or a transform drops data, name the point of no return and provide a tested forward repair or restore path. Never call a backup a proven recovery without restore proof.
- Deliver scripts, tests, rollout order, stop conditions, recovery limits, and unrun checks. Local rehearsal never authorizes live production deploys, backfills, or destructive cleanup.
