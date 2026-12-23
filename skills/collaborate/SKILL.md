---
name: collaborate
description: "Coordinate agents or independent bots to divide work, compare competing solutions, review independently, hand off ongoing work or integrate results through host channels or project files."
---

# Collaborate

Solo work needs no coordination. Use authorized native channels within a host and [project files](references/files.md) across independent bots or sessions. A task file alone grants no permission to spawn, publish or merge. If assigned a slice, return its evidence without starting another coordination loop.

## Combine results

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.

- **Coverage.** Split independently checkable outcomes. Name the accepted output that unblocks dependent work.
- **Competing solutions.** [Compare candidates](references/candidates.md) only within the contested slice.
- **Independent review.** Treat as coverage even with identical briefs. [Combine findings](references/review.md) because one reviewer may find the only real defect.

## Assign or hand off

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Specify inputs including local edits, write boundaries and return channel. Pass changes to affected workers.

Carry a requested specialist Skill's decisive criteria into the brief even if the recipient lacks it. For diagnosis, ask which observation distinguishes two causes and which prediction failed. Flag inaccessible required methods.

For code or tests, name [project standards](references/standards.md), sources and checks. Workers must read and follow applicable rules before editing.

Give each worker its own writable output when it writes. Check [Shared state](references/shared-state.md) before assigning overlapping writes, including generated outputs, databases and test fixtures. Isolate competing implementations.

When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Integrate

A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front.

For `first pass`, stop checking candidates in that race once one meets the original acceptance criteria. Other required slices and integration checks still apply.

Verify each result you rely on at the agreed revision by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Verify the combined path against the goal and shared constraints. Recover stale or missing required evidence where authorized. Failed or missing required checks leave the affected outcome open. Optional checks do not gate acceptance, but investigate any evidence of a violation. Report the decision and gaps, separating individual results from integration.

If a plan exists, only its authorized owner updates it in place with verified results, evidence and the next action or blocker. For read-only work or another owner, return the proposed update through the agreed channel. No new plan or log is required.
