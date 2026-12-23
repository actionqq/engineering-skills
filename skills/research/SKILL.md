---
name: research
description: "Use for in-depth engineering investigations across conflicting sources, historical design rationale, version differences or disputed performance claims."
---

# Research

Frame the uncertainty as a question whose answer could change a decision. Identify the relevant release, environment or time period. State what evidence would distinguish the live explanations before collecting more material.

## Match evidence to the claim

Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.

- Intended behavior belongs to the applicable contract or specification. Actual behavior can be checked against the deployed version, source and a focused reproduction.
- When the answer depends on a version, distinguish the project's declared range from the version resolved in the lockfile and the one actually running. Use the evidence closest to the target environment. Check the matching official reference, release notes or source revision. State when only another version is documented.
- For historical motivation read [Why](references/why.md). Separate the reason recorded at the time from what the code does today.
- For performance estimates or comparisons use the [Benchmark checklist](references/benchmark-checklist.md).

When sources conflict, align dates, versions, configuration and definitions. When official sources conflict with each other (e.g. a migration guide contradicts the API reference), surface the discrepancy to the user and verify which pattern actually works against the detected version. Use the smallest feasible, authorized check. A local success can coexist with a documented limitation on another platform. If the evidence cannot settle it, give the competing interpretations and what would resolve them.

Answer with the finding first. Link material claims to a specific source, revision, or reproducible observation. Distinguish inference from direct evidence. Include the limits that matter to the user's decision. Stop when further reading cannot change that decision. Use the requested medium without creating a research file by default.
