---
name: work-plan
description: "Turn an agreed outcome into verifiable tasks, order dependencies and migrations, or update an existing plan after progress, interruption or a scope change."
---

# Work Plan

Reuse an existing plan when available. Follow project conventions and the requested medium. Planning alone does not authorize implementation, delegation, tickets or commits. For interruptions, progress or scope changes, [resume and replan](references/replan.md) only affected work. A status request needs just evidence and next steps.

## Work backward from acceptance

What must be TRUE for this goal to be achieved? What must EXIST for this to be true? What must be CONNECTED for this to function? Where is this most likely to break?

Trace one example through the current implementation, agreed design and project rules. Put a feasibility probe before any work that depends on its answer.

## Size tasks by outcome

A completed slice is demoable or verifiable on its own. A thin working export exposes contract mistakes before every schema is finished.

A task is the smallest unit that carries its own test cycle and is worth a
fresh reviewer's gate. When drawing task boundaries: fold setup,
configuration, scaffolding, and documentation steps into the task whose
deliverable needs them; split only where a reviewer could meaningfully
reject one task while approving its neighbor. Each task ends with an
independently testable deliverable.

This sizing test requires no reviewer. For wide refactors, persisted data, contract changes or mixed deployments, see [Migration](references/migration.md).

Give each task a scope, result, required inputs and a check with observable success. A simple chain needs only an ordered list. For detailed plans or handoffs, see [Writing an executable plan](references/implementation-plan.md).

## Order by evidence

For each dependency, name the output that must pass its checks or the decision that must be settled before work proceeds. Honor project gates. Mark parallel work and flag overlapping writes.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix. The subtraction before the reshape. The baseline before the treatment.

A regression test and its fix form one unit. Only the passing run unblocks dependent work.

Check requirement coverage and shared contracts. End with the scenario and expected result proving the combined outcome. Planned checks remain unverified.
