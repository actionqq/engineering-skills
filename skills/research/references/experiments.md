# Engineering Experiments

Use when feasibility or performance depends on real protocols, versions, data, timing, resources, or migration behavior.

## Design around the decisive real boundary

- State the exact version, representative call/workload, controlled variables, and observation (or agreed threshold) that settles the question.
- Keep the decisive boundary real: mocks cannot prove remote protocols; in-memory stores cannot prove DB constraints, isolation, or crash durability.

## Compatibility probes

- Pin dependency/runtime versions and config; exercise the real API/protocol, serialization, and key error paths.
- For rolling upgrades, test old-reader/new-writer, new-reader/old-writer, retained data/messages, and fallbacks—list any untested pair explicitly.

## Performance benchmarks (validity checklist)

- **Verify the work actually happened.** Confirm the timed region ran the real work and produced correct output; count errors, retries, timeouts, and 429s/rejections that make broken paths look fast.
- **Keep diagnostic overhead out of timings.** Run profilers and extra tracing separately from reported timing runs (identical instrumentation can skew two implementations differently).
- **Control bias and drift.** Record baseline, data scale/distribution, concurrency, hardware, warm-up, and cache state; verify the load generator, logging, or host contention is not the bottleneck. Compare equivalent production-relevant settings, **interleave A/B runs** when drift or cache state can bias blocks, and collect enough repetitions to prove the gap exceeds run-to-run variance.
- **Sanity-check physical/algorithmic bounds.** Name the limiting resource (CPU, cores, disk/network bandwidth, component share of end-to-end latency). Investigate implausible speedups as harness bugs first; report tail latency (p95/p99) and error rate alongside medians—a median win that regresses tail or errors fails the requirement. Report inconclusive comparisons honestly when a side is untuned or the limiter is unknown.

## Migration and safety boundaries

- Test on disposable representative data (noting what production traits it omits): conversion integrity (values, not just counts), restartability, duplicate runs, partial failures, mixed-version coexistence, and code rollback vs forward-only data recovery.
- Check authorization before side effects or running untrusted artifacts; a temp directory is not a security sandbox. Never substitute an easier check and carry over the original conclusion—failed or blocked experiments are valid results.
