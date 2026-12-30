---
name: research
description: "Resolve disputed facts and version differences, trace historical choices or evaluate a proposal against project goals and evidence."
---

# Research

Frame the uncertainty as a question whose answer could change a decision. Identify the relevant release, environment or time period. Before collecting more material, identify the evidence that would distinguish plausible explanations.

## Which source can settle the question?

**Adoption or a new idea** → [compare the proposal with current behavior](references/empirical-research.md). For a factual question alone, settle that fact and stop.

Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.

- Intended behavior → applicable contract or specification.
- Actual behavior → [match existing evidence to the claim](../principle-match-evidence/SKILL.md). Check the deployed version, relevant source and available run records. Honor explicit reruns and project gates. Otherwise, run a focused reproduction only if it could change the answer.
- Version difference → distinguish the project's declared range from the version resolved in the lockfile and the one actually running. Use the evidence closest to the target environment. Check the matching official reference, release notes or source revision. State when only another version is documented.
- Historical motivation → [Why](references/why.md). Separate the reason recorded at the time from what the code does today.
- Performance estimate or comparison → [Benchmark checklist](references/benchmark-checklist.md).

## What if sources disagree?

Align dates, versions, configuration and definitions. For earlier runs, check what actually ran and which environment the result describes. A build log can confirm which package was installed in the final image. Repeating that build cannot show whether the workload starts on the target host.

When official sources conflict with each other (e.g. a migration guide contradicts the API reference), surface the discrepancy to the user and verify which pattern actually works against the detected version. If existing records leave that open, use the smallest feasible, authorized check. A local success can coexist with a documented limitation on another platform. If the evidence cannot settle it, give the competing interpretations and what would resolve them.

## When to stop

Stop when further reading cannot change the decision. Lead with the finding. Link material claims to a specific source, revision, or reproducible observation. Distinguish inference from direct evidence. Include the limits that matter to the user's decision. Use the requested medium without creating a research file by default.
