---
name: collaborate
description: "Coordinate agents or independent bots. Divide work, compare solutions, run independent reviews, hand off tasks or integrate results."
---

# Collaborate

- Solo task → work directly.
- Assigned slice → [return evidence within the assigned scope](references/worker.md). Avoid nested coordination.
- Handoff only → name the next owner and resume point. Stop after the handoff.

## How should results combine?

Set the acceptance condition and expected artifact or report for each participant before dispatch.

- **Coverage** → split independently checkable outcomes. Name the accepted output that unblocks dependent work.
- **Competing solutions** → [compare candidates](references/candidates.md) only for the contested part. Choose first verified result, ranking or synthesis up front.
- **Independent review** → [combine verified findings](references/review.md). One reviewer may find the only real defect.

## Which channel and context?

For [model and context choices](../model-selection/SKILL.md), honor the user's choice of environment, agent or model. If unavailable, report the gap and use only an authorized alternative. Permission to parallelize alone does not authorize sharing project data with another provider.

Use the current session's authorized tools for delegation, isolation and results, even across models. Follow the environment's instructions. Reuse suitable tasks, workers and progress records.

- Follow-up fix → continue with the original implementer where practical.
- Second independent opinion → fresh context without the first verdict.
- File handoff requested, recipient unreachable or necessary context lost → [project files](references/files.md). Use another authorized channel only to fill a gap.

Preparing a brief alone neither dispatches work nor grants permission to spawn, publish or merge.

## Can the recipient act on the brief alone?

**Assignment.** Give the goal, scope, inputs, task, write boundaries and return channel. Confirm access to the intended revision including local edits. Pass changes to affected workers.

**Acceptance.** Include the deciding example, how to verify it and what to report. Share relevant raw evidence and its limits. For results others rely on, request output or an accessible run link tied to the tested snapshot.

- Specialist requested → include its decisive criteria even if absent at the destination. For diagnosis, ask which observation distinguishes two causes and which prediction failed. Flag inaccessible required methods.
- Code or tests → name [project standards](references/standards.md), sources and checks. Workers must read and follow applicable rules before editing.
- Concurrent writes → give each worker separate outputs. Check [shared state](references/shared-state.md) before assigning overlapping writes, including generated files, databases and fixtures. Isolate competing implementations.
- Commit verification or measurement → name exact SHAs. For measurements, include the sample definition, count and order. Return the revision and method with the result.

## Integrate

1. **Account for required outcomes.** Apply the agreed selection rule. An idle or finished worker may have returned partial results. After a timeout, [check the original task and its effects](../principle-safe-replay/SKILL.md) before reassigning it.
2. **Inspect the artifacts.** [Check the evidence](../principle-match-evidence/SKILL.md) behind results you rely on. A worker status or unsupported summary cannot establish success.
3. **Check integration.** Reuse matching evidence for the combined path. If individual checks leave the interaction in doubt, check it directly within scope. Recover missing or stale required evidence where authorized. Failed or missing required checks leave the affected outcome open. An optional check is worth running only if it could change the verdict. Investigate any violation it reveals.
4. **Report the decision and gaps.** Separate individual results from integration. Explain a shared decision once. A worker's principle citation cannot substitute for checking the result. Only the authorized owner updates an existing plan with verified results, evidence and the next action or blocker. For read-only work or another owner, return the proposed update. No new plan or log is required.
