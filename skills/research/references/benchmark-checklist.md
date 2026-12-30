# Benchmark checklist

Define the claim in terms of a representative workload, a unit of completed work and the outcome that matters. For a queue, requests accepted and jobs completed measure different things. When reviewing published results, identify any missing evidence before drawing conclusions.

## Check what was measured

Read the measurement script. Note what it times, counts, and ignores. Confirm the work ran inside the timed region: the request reached the server, the rows were written, the bytes were read, and the code used the result. Lazy code (generators nobody iterates, promises nobody awaits, results the JIT can discard) and timeouts produce numbers for work that never happened.

Count failures and non-success responses, and check that outputs are correct, not just present. Rejections are often fast, and timeouts and retries are slow. Check skipped and outstanding work. A faster run that silently drops work is a failed comparison.

**For a quick ballpark the user asked for,** one run is enough. Still verify correctness and that the work completed inside the timed region. Label the result as one run and stop here unless it looks suspect. A choice between options is never a ballpark.

## Compare options fairly

Hold inputs, correctness criteria, versions, resource limits and concurrency comparable. Match build mode, batching, pools and cache state to the intended deployment. Report deliberate differences.

**For an adoption decision,** give each side comparable tuning effort within the same operational constraints. Keep settings required for correctness, such as per-row durability. If an avoidable setting limits only one side, such as running a debug build against a release build, account for it. Tune it and measure again before you pick a winner. If you cannot tune it, do not pick a winner from that run. A comparison of defaults can answer a question about those defaults alone.

Check background load and throttling. Interleave baseline and candidate runs if conditions drift. Use enough independent trials to see variation. Keep the raw observations or a reproducible command when possible.

## Check whether the gain is plausible

Name the limiter. Profile in a run you do not report, because profilers and tracers slow the work down. Watch the load generator too: if it saturates first, you measured the load generator. If a purported CPU optimization moves no CPU time, investigate what else changed before attributing the gain.

Compare bytes per second with disk and network bandwidth, operations per second times cost per operation with your cores, and the time saved with the time the changed piece took. For example, if a serial step takes 10% of total time, eliminating it alone saves at most 10% of the time or raises throughput by about 11%, all else equal. A larger gain calls for checking the baseline, caches, skipped work and indirect effects.

Next to any micro result, measure the end-to-end path a user waits on, with realistic data sizes and concurrency, and report the micro result as a share of the whole. If only a microbenchmark is available, limit the conclusion to that operation.

## Report the result

Lead with the verdict: faster, slower, no measurable difference, or inconclusive. Report absolute results alongside the relative change, sample size, spread and relevant environment. For latency include the tail when users experience it. If an uncontrolled difference or ordinary variation could explain the result, leave the comparison unresolved. Separate the measured difference from an unproven explanation.
