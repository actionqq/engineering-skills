---
name: work-plan
description: "Decide whether to split agreed work, sequence verifiable tasks and migrations, or resume and revise a plan."
---

# Work plan

Follow the requested scope and medium. Planning alone grants no authority to implement, delegate, create tickets or commit.

## Is a breakdown useful?

Reuse the design or existing plan. [Check the evidence](../seven-mode/principles/match-evidence.md) when recording or reusing results.

- **Interruption, progress or changed scope** → [reconcile the current state](references/replan.md). For status only, report what still holds and the next safe step, then stop. Otherwise replan only affected work.
- **Optional breakdown** → if one implementer can go straight from design through acceptance, explain why and recommend direct implementation. Stop.
- **Explicit breakdown, staged delivery, assignment or a useful resume point** → [split by verifiable outcomes](../seven-mode/principles/sequence-verifiable-units.md). Respond in chat unless the user or project requires a file.

## Work backward from acceptance

What must be TRUE for this goal to be achieved? What must EXIST for this to be true? What must be CONNECTED for this to function? Where is this most likely to break?

Trace one example through the current implementation, agreed design and project rules. Put a feasibility probe before any work that depends on its answer.

## Size tasks by outcome

A completed slice is demoable or verifiable on its own. A thin working export exposes contract mistakes before every schema is finished.

Fold setup, configuration, scaffolding, and documentation steps into the task whose deliverable needs them. Split only where a reviewer could meaningfully reject one task while approving its neighbor. Use this as a sizing test even on solo work. Keep any required regression coverage with its fix.

A plan is the set of decisions the implementer cannot make alone. Leave local choices and steps to the builder.

- Shared decision risks incompatible results or costly rework → [clarify that boundary](references/implementation-plan.md) for the affected tasks.
- Wide refactor, mixed deployment or old records and messages affected by a format change → [identify affected consumers](../seven-mode/principles/trace-consumers.md) and plan the [migration checks](references/migration.md).

## Order by evidence

Default to an ordered list. For each task, give the outcome, how to observe success and any decision or verified result needed to start. Link the relevant design or project rule by section.

Name the result that releases dependent work and what can proceed if that result is missing. For parallel work, flag overlapping writes separately. Assignment and coordination belong to execution.

Check requirement coverage and shared contracts. End with the scenario and expected result proving the combined outcome. For optional new tests, [identify the added protection](../seven-mode/principles/test-behavior.md). Planned checks remain unverified.
