# Runtime Behavior and Failure Windows

Use when correctness spans multiple processes, durable stores, async workers, or independently failing dependencies. Keep the simplest topology that satisfies requirements—queues and extra services must earn their existence.

## Trace one operation end to end

- Map ingress, execution owners, durable state, external effects, and caller-visible results (process/trust boundaries ≠ source directories). Add a short sequence or state table when timing/ownership is non-obvious.
- For work promised to survive restarts, name the authoritative store, its writer, the exact durability commit point, replay identity, and what readers observe between acknowledgement, completion, and external effects.

## Walk every failure window

- Start from what callers observe if a dependency fails: if propagating the error fulfills the contract cleanly, use the normal error path.
- Wherever an effect commits separately from another write or ack, trace crashes and lost responses on both sides, plus redelivery, concurrency, stale workers, and reordering where the transport permits them.
- *Example:* a worker commits a DB update and crashes before acking the message—redelivery must not repeat a non-repeatable side effect; queue delivery guarantees alone cannot make an external API call atomic with DB writes, so place deduplication or recovery at that boundary.
- For resumable commands/workers, walk replay starting from committed state. Reuse existing idempotent transactions when they converge; add durable op records, outbox, fencing, compensation, or manual repair only for real remaining windows, and name any window left open.
- For timeouts/cancellations that leave work running, define caller-visible state, reconciliation, failed-compensation ownership, and terminal failure visibility after retries exhaust.

## Bound load and expose operator signals

- Reason from actual workloads for deadlines, retry budgets (watch multiplicative retry storms across layers), concurrency caps, queue growth, and overload behavior for already-accepted work; flag assumptions needing measurement.
- Expose caller/operator progress and reuse correlation IDs safely across boundaries. Define how operators detect failures, verify recovery, and—when backup/restore applies—prove restore capability and acceptable data loss.
