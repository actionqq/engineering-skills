# Evidence, Disagreement, and Confidence

Use when answers depend on source quality, exact versions, historical rationale, or conflicting observations.

## Track evidence strength and exact versions

Record claim, primary source/locator, version/revision/tier, date, environment, observation, and limit (inline for short answers; compact ledger for consequential comparisons).

- **Official docs:** support guarantee only within documented config/tier; vendor assertions establish promises, not independent confirmation.
- **Source code:** implementation at that revision, not an eternal API contract.
- **Experiment:** observation under recorded inputs and environment.
- **Inference:** evidence + explicit assumptions.
- Absence of a warning or documented limit is not proof of safety or unlimited capacity; multiple derivative blog posts count as one origin.
- **Match the actual running build.** Manifest range ≠ lockfile resolution ≠ deployed image (e.g., `2.x` manifest with `2.3` locked means a `2.4` feature is an upgrade option, not current support). Verify against the closest environment artifact and label unknown production versions explicitly.

## Separate mechanism, historical motive, and present judgment

| Question type | Valid evidence |
|---|---|
| How it works at a revision | Code, config, and execution when needed |
| Why it was originally chosen | Introducing commit, PR discussion, ADR, or issue |
| Whether it is still right today | Current requirements, constraints, alternatives, and behavior (labeled as present judgment) |

- For historical motives, trace the **introducing** change (the latest editor may have only moved/formatted code) and any later substantive revisions.
- Never present inferred engineering benefits as the original author's motive. *Example:* code caching provider responses for 10 minutes proves the mechanism; only the introducing PR/ADR proves it was chosen for a provider quota, and neither proves 10 minutes fits today's quota/freshness needs. Preserve conflicting dated accounts rather than smoothing them into one story.

## Challenge provisional answers and diagnose conflicts

- Actively look for disconfirming evidence (unsupported modes, edge versions, independent workload benchmarks) when it could flip the decision.
- Before declaring sources contradictory, compare definitions, version, mode, workload, hardware, scale, warm-up, and success criteria. *Example:* "v2 supports concurrent server-side batches" does not answer an offline-mode project if offline mode stays serialized; warm-cache throughput does not rebut cold-start latency.
- Use qualitative confidence (no invented probabilities). Stop once additional sources cannot change a material decision; if one missing fact could flip it, name the smallest check to resolve it.
