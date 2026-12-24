---
name: collaborate
description: "Coordinate agents or independent bots using available collaboration channels to divide work, compare solutions, review independently, hand off ongoing work or integrate results."
---

# Collaborate

Solo work needs no coordination. If assigned a slice, return its evidence through the agreed channel without starting another coordination loop. For a handoff alone, identify the next owner and resume point without taking on supervision.

## Combine results

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.

- **Coverage.** Split independently checkable outcomes. Name the accepted output that unblocks dependent work.
- **Competing solutions.** [Compare candidates](references/candidates.md) only within the contested slice.
- **Independent review.** Treat as coverage even with identical briefs. [Combine findings](references/review.md) because one reviewer may find the only real defect.

## Choose how to coordinate

Honor the user's choice of environment, agent or model. If unavailable, report the gap and use only an authorized alternative. Permission to parallelize alone does not authorize sharing project data with another provider.

Prefer the current session's authorized tools for delegation, workspace isolation and receiving results, even across models. Follow the environment's operating instructions. Reuse suitable tasks, workers and progress records. For example, continue a fix with the original implementer. For a second independent opinion, use a fresh context without the first verdict.

Use another authorized channel only to fill a gap. Use [project files](references/files.md) for a requested file handoff or when existing channels cannot reach the recipient or preserve the required context. Preparing a brief alone neither dispatches work nor grants permission to spawn, publish or merge.

## Assign or hand off

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Specify inputs, write boundaries and the return channel. Confirm the recipient can access the intended revision including relevant local edits. Pass changes to affected workers.

Carry a requested specialist Skill's decisive criteria into the brief even if the recipient lacks it. For diagnosis, ask which observation distinguishes two causes and which prediction failed. Flag inaccessible required methods.

For code or tests, name [project standards](references/standards.md), sources and checks. Workers must read and follow applicable rules before editing.

Give each worker its own writable output when it writes. Check [Shared state](references/shared-state.md) before assigning overlapping writes, including generated outputs, databases and test fixtures. Isolate competing implementations.

When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Integrate

A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front.

If a wait times out, check the original task before retrying to avoid duplicate work. A worker marked idle or done may be blocked or have returned only partial results.

Verify each result you rely on at the agreed revision by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Verify the combined path against the goal and shared constraints. Recover stale or missing required evidence where authorized. Failed or missing required checks leave the affected outcome open. Optional checks do not gate acceptance, but investigate any evidence of a violation. Report the decision and gaps, separating individual results from integration.

If a plan exists, only its authorized owner updates it in place with verified results, evidence and the next action or blocker. For read-only work or another owner, return the proposed update through the agreed channel. No new plan or log is required.
