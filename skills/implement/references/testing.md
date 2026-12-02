# Behavior and Test Design

Use for dedicated test plans, coverage additions, or new behavior whose verification seam is not obvious. For test-plan-only requests, deliver concrete cases and prerequisites without editing product or test code.

## Pick the right seam

- Start from observable contracts, invariants, recent bugs, and failure consequences (normal, boundary, error, concurrency, recovery, permissions).
- Observe at the layer of the claim: API tests for caller behavior, direct storage checks for DB uniqueness/transactions/stored formats.
- **Compare candidate seams.** When multiple seams fit, note in one line what each catches and misses, then pick the smallest seam that falsifies the claim without conflating unrelated layers. Do not expose private helpers just to test incidental orchestration.

## Make every test falsifiable and independent

- Name the exact broken behavior that would turn the test red. Delete or fix tests that stay green when the behavior breaks, or break on pure internal refactors (*change-detector tests*).
- Test behavior your code owns, not framework mechanics (unless project config or integration can violate the contract).
- **Independent oracles.** Derive expected values from requirements, worked literals, invariants, or an independent reference—never recompute them by calling the same implementation logic. For idempotency, inspect durable side effects after repeated calls rather than one mock call count.

## Use property tests when examples leave input gaps

Use generated inputs when a contract holds across a wide value/sequence domain and project tools justify the setup:

| Contract | Property | Required companion check |
|---|---|---|
| Lossless encode/decode | Round-trip recovers value under contract equality | Independent format literals (both halves can share a bug) |
| Canonicalizer | Idempotent (`f(f(x)) == f(x)`) | Examples requiring real normalization (identity also passes) |
| Sorting | Ordered output with identical elements and multiplicities | Non-empty/multiset checks (ordering alone accepts `[]`); stability only if promised |
| Differential replacement | Matches trusted oracle on valid inputs and errors | Explicit valid domain (legacy bugs are not auto-requirements) |

- Generate valid structured inputs directly (avoid high discard rates), retain boundary examples, and test invalid inputs separately against their rejection contract.
- On failure, keep and shrink the counterexample, then classify the cause (broken property, invalid precondition, wrong assertion, spec gap, or harness error) before editing. Keep a permanent regression case and rerun the property.

## Iterate in vertical slices

1. Write one focused scenario at the chosen seam.
2. Run it and confirm it fails for the **behavioral** reason (not syntax/setup).
3. Implement minimal code to pass it; rerun targeted and nearby checks.
4. Refactor under green tests, then move to the next risk-driven slice.

Avoid bulk horizontal test suites against imagined interfaces (a compact table of known boundary examples is fine).

## Control nondeterminism

- Control clocks, randomness, external state, and scheduling. Wait for observable completion with bounded deadlines instead of arbitrary sleeps; use explicit timing assertions only when elapsed time is the requirement.
- Force suspected races via explicit barriers/interleavings rather than random stress loops.
- Read [Dependency fidelity](fidelity.md) when introducing mocks or fakes. Report executed results separately from planned cases; never weaken valid assertions to get green output.
