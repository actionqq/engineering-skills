# Published Interfaces and Compatibility

Use for APIs, events, schemas, or libraries whose consumers evolve independently. Private functions edited atomically with all callers do not need public versioning.

## Define the real wire boundary

- Identify actual consumers, owners, deployed versions, generated clients, and rollout constraints. Inspect wire formats and serializers, not just source types—unknown consumers are an unresolved risk, not proof none exist.
- Define observable inputs, outputs, errors, and side effects: distinguish omitted vs `null` vs empty vs default vs unknown fields, and return stable machine-readable errors with clear retry semantics (no internal leaks). Check authoritative protocol specs when wire syntax matters.

## Evolve by what consumers observe

- Classify changes from the reader's perspective: optional fields can break strict decoders; new enum values can break exhaustive switches; source renames are not safe wire renames. Test against real consumer contract fixtures, not just newly compiled shared types.
- Prefer compatible extensions for rolling deployments. An authorized coordinated break is valid when affected consumers, deploy order, and recovery limits are explicit.
- Deprecations require a named replacement (if any), communication owner, retirement condition, and consumer evidence—never invent arbitrary removal dates.

## Specify retries, authorization, and bounds

- **Idempotency & replay:** trace lost-response timeouts. Pure value-setting may already be idempotent; non-repeatable writes (e.g., order creation) need an operation identity—reuse an existing key or specify idempotency-key scope, concurrent-duplicate handling, payload-mismatch rejection, result retrieval, and TTL, and explain how the identity record and effect commit consistently across covered failures (an in-memory cache or uncoordinated check-then-write cannot establish durable at-most-once effects).
- **Authorization & input safety:** separate authentication from object/tenant/field authorization; derive ownership from trusted context; validate both incoming requests and third-party responses; block mass assignment of privileged fields under forward-compatible parsing; for user-supplied fetch URLs, guard redirects and resolved IPs (not just hostname strings).
- **Bounds & pagination:** cap costly inputs/outputs with justified limits; specify sort order, tie-breakers, cursor scope, and snapshot vs live behavior under concurrent writes.
- Pair contracts with distinguishing examples (old reader seeing a new enum, lost-response retry replay, cross-owner access denial).
