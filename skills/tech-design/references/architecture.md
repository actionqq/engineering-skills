# Architecture and Module Depth

Use for logical responsibilities, caller contracts, seams, and state isolation. Moving files alone cannot fix a responsibility boundary.

## Optimize for depth, leverage, and locality

- **Contract:** everything callers must know (operations, data, preconditions, ordering, config, errors, side effects, lifecycle, consistency)—a tiny signature can still hide heavy burden.
- **Depth & leverage:** coherent capability delivered per unit of caller burden (not implementation line count).
- **Locality:** one sensible owner for a change, its bugs, and its verification.
- **Seam:** a concrete point where behavior can be selected/substituted without editing that code (name its enabling point); an **adapter** translates a concrete dependency at a boundary.

## Decide what to hide or keep separate

- Trace callers for repeated policy, sequencing, validation, error recovery, provider shapes, and test setup; check change history for recurring co-change pressure.
- **Inlining test:** imagine inlining a layer while preserving behavior. If callers now duplicate policy, recovery, or translation, the boundary earns its keep; if it only removes pass-through forwarding, consider collapsing it.
- Check counterevidence before merging: independent auth, failure domains, deployment, transactions, ownership, or change axes justify separation. Thin routes, adapters, generated clients, and composition roots are intentionally thin; avoid god facades over unrelated policies.

## Concentrate boundary handling and split shared state

- **Boundary discipline:** parse, validate, and convert raw external data (CLI, config, network, storage, third-party APIs) at the entry boundary into owned domain types. Inside that boundary, trust established invariants; re-validate only at another independently exposed boundary. Keep transport/storage/framework shapes private behind a thin shell.
- **Separate before serializing shared state:** when concurrent actors appear to need a lock, first split independent writes into separate files, keys, records, branches, or state objects and merge on read. Add structural serialization (single writer, lock, CAS, sequential phases) only for a real shared invariant—prose conventions are not concurrency control.

## Design from caller scenarios and dependency axes

Exercise normal, invalid-input, partial-failure, cancellation, retry, and lifecycle scenarios. Keep effects visible without leaking private collaborators or dumping orchestration into giant options bags.

| Dependency axis | Check |
|---|---|
| In-process vs remote | Serialization, latency, cancellation, partial failure |
| Owned vs third-party | Change authority, support, compatibility |
| Trust & identity | Validation, authorization, delegated identity |
| Transaction & consistency | Atomicity, visibility, compensation |
| Resource ownership | Acquisition, sharing, cleanup, shutdown |
| Volatility | Whether hiding provider churn buys real stability |
| Substitute fidelity | What fakes prove vs what requires the real dependency |

- Inject stable dependencies at construction instead of threading them through every caller. Express ports in application terms rather than mirroring a vendor SDK.
- Read [Competing designs](alternatives.md) for costly-to-reverse interfaces with multiple shapes, and [Structure and migration](structure.md) for physical placement/enforcement.
- When evolving an existing cluster, protect behavior first, move one responsibility at a time, give temporary facades named consumers + retirement conditions, and compare total end-to-end complexity (including adapters, config, and ops).
