# Reproduction, Timing, and Observability

Use when the feedback loop is missing, flaky, slow, order-dependent, or performance-related.

## Build a faithful minimal loop

- Capture input, version, config, state, expected behavior, and observed failure. Observe the actual symptom ("did not crash" is insufficient when data or side effects are wrong).
- Pick the shortest reliable loop (unit/API call, replay, reduced harness, differential run, or trace). Shrink inputs one at a time, rerunning each step; restore any condition whose removal changes the error.
- Separate behavioral failures from setup/environment failures (missing creds, down services, broken runners).
- **Verify forced-red integrity.** When mutating code, fixtures, or config to verify a test catches the bug, confirm via diff or direct check that the mutation actually landed—and verify the failure matches the injected fault so no-op edits, stale builds, baseline failures, or setup errors cannot masquerade as detection.

## Intermittent and order-dependent bugs

- Record sample count, failure rate, seeds, concurrency, and environment. Force suspected races with explicit barriers or controlled scheduling instead of blind stress loops.
- For order-dependent test failures, compare isolated vs ordered runs and bisect the preceding test sequence for leaked globals, mutable defaults, shared files/DB state, env vars, timers, or dangling tasks.
- **Wait on conditions, not sleeps.** Poll fresh state against an observable condition with a bounded deadline and clear diagnostics. When elapsed time *is* the contract (debounce, lease expiry, rate limit), control the clock or assert the real deadline—never let polling mask a broken timeout.

## Bisect regressions cleanly

- When a reliable check separates known-good from known-bad revisions, bisect in an isolated checkout without touching the user's working tree.
- Skip build/harness failures as untestable (not as bug occurrences). Watch for flaky runs or revert-and-reintroduce cycles that violate single-transition assumptions. Confirm the candidate commit by tracing the changed path and targeted repro—bisect finds a boundary, not the explanation.

## Performance regressions

- Measure user-relevant metrics (latency, throughput, error rate, resource cost) under matched workload, data size, cache state, and warm-up against a known-good baseline.
- Profile or inspect query plans/targeted timings before broad logging that distorts timings. Watch for shifts that improve one path while worsening tail latency or downstream load.

## Verify the original scenario or state limits

- Rerun the original captured scenario after the fix; a focused unit test proves the repaired boundary, not the full symptom. Report narrower checks as partial verification.
- When reproduction is unavailable, narrow hypotheses from traces and source, state what was tried and excluded, and name the exact next artifact/access required. Production probes require explicit authorization and a removal plan.
