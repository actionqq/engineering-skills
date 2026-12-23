---
name: work-plan
description: "Decide whether to split agreed work into tasks, sequence verifiable outcomes and migrations, or resume and revise an existing plan."
---

# Work Plan

Follow the requested scope and medium. Planning alone does not authorize implementation, delegation, tickets or commits. For interruptions, progress or scope changes, [resume and replan](references/replan.md) only affected work. A status request needs just evidence and next steps.

## Decide whether to split

Reuse any breakdown in the design or existing plan. Split where an explicit dependency, staged delivery, independent assignment or a point to resume later changes how the work proceeds.

When the user leaves the decision open and one implementer can work straight from the design through acceptance, recommend proceeding from it and briefly explain why. That completes the planning request. When a breakdown is useful or explicitly requested, give it in the response unless the user or project requires a file.

## Work backward from acceptance

What must be TRUE for this goal to be achieved? What must EXIST for this to be true? What must be CONNECTED for this to function? Where is this most likely to break?

Trace one example through the current implementation, agreed design and project rules. Put a feasibility probe before any work that depends on its answer.

## Size tasks by outcome

A completed slice is demoable or verifiable on its own. Choose the smallest such slice. A thin working export exposes contract mistakes before every schema is finished.

Fold setup, configuration, scaffolding, and documentation steps into the task whose deliverable needs them. Split only where a reviewer could meaningfully reject one task while approving its neighbor. A regression test and its fix form one unit.

This sizing test requires no reviewer. For wide refactors, persisted data, contract changes or mixed deployments, see [Migration](references/migration.md).

A plan is the set of decisions the implementer cannot make alone. Leave local choices and steps to the builder. If a missing shared decision could lead to incompatible results or costly rework, [clarify that boundary](references/implementation-plan.md) for the affected tasks.

## Order by evidence

Default to an ordered list. Give each task its outcome, how to observe success and any decision or verified result needed to start. Link the relevant design or project rule by section.

Honor project gates and sequence tasks where acceptance depends on it. For example, schedule a baseline measurement before a change that would erase it. For parallel work, flag overlapping writes separately. Assignment and coordination belong to execution.

Check requirement coverage and shared contracts. End with the scenario and expected result proving the combined outcome. Planned checks remain unverified.
