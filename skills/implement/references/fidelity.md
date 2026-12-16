# Dependency Fidelity

Use when tests depend on mocks, fakes, real local resources, clocks, or environment wiring.

## Choose the lightest faithful substitute

Introduce a substitute only because a dependency is nondeterministic, slow/costly, remote, or externally owned. Do not mock owned collaborators by reflex or create interfaces solely for a mocking library.

| Dependency | Fast feedback option | Fidelity still required |
|---|---|---|
| Owned pure logic | Real implementation | Boundary and algorithm cases |
| Local storage | Disposable real resource where practical | Real schema, constraints, transactions |
| Remote owned API | Deterministic contract fake | Serialization, error mapping, real adapter compatibility |
| Third-party service | Bounded fake or approved recordings | Auth, quotas, provider quirks, real failure modes |
| Clock / random / scheduler | Controlled value or schedule | Real timing/integration where behavior depends on it |

- Prefer domain/operation-shaped boundaries over generic transport stubs whose setup reimplements routing.
- Inject stable dependencies at composition roots rather than threading clocks or clients through every caller.

## Expose fidelity gaps explicitly

- Name what the fake omits (e.g., an in-memory map misses DB unique constraints; a local queue misses provider ordering; an HTTP stub misses auth, quotas, cancellation, and retries).
- For interchangeable implementations, run a shared contract suite across them at the boundary.
- Assert observable outcomes and durable state over call order. Assert interactions only when the interaction *is* the contract (bounded retries, emitted audit events, mandated external calls).
- Isolate resources and clean up so parallel tests never interfere. When real integration testing is unavailable, mark it unverified rather than stretching unit-test claims.
