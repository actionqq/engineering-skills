---
name: tech-design
description: "Resolve requirements, compare architectures and technologies, or write and revise a technical design."
---

# Technical design

Start with the outcome, affected users or callers and settled constraints. For existing behavior, trace one path through code, tests or contracts. Distinguish current behavior from the requested change. For new work, start with an observable example.

## What remains undecided?

- Unsettled success criteria for a subsystem → [define the outcome](../project-goals/SKILL.md). A disputed benefit would change the design → [compare it with current behavior](../research/references/empirical-research.md). Reuse settled goals and decisions.
- Competing interpretations or terms → [find the example where they diverge](references/requirements.md).
- Repeated state checks or invalid combinations → [model the domain](../principle-model-the-domain/SKILL.md).
- Interface detail or restriction that could exclude a valid caller → [check the contract](../principle-respect-the-contract/SKILL.md). For a library capability, check the version the project uses. Stop if that settles the choice.
- Architectural change or review → [compare boundaries and costs](../codebase-design/SKILL.md). Do the same when ownership is disputed, callers duplicate work or carry growing responsibilities, or a technology choice moves a module boundary.
- Race, interaction or numerical invariant → [choose a discriminating example](../principle-test-behavior/references/test-design.md). Specify what would settle acceptance within the design scope.
- Incoming review or conflicting proposals → [verify the problem](references/feedback.md), then [weigh the remedy](../principle-justify-complexity/SKILL.md). Repeated failures → [challenge the premise](../principle-challenge-the-premise/SKILL.md).
- Writing or revising a document → [update the owning decision](references/decisions.md). Check that its reasons and limits survive.

## What would reverse the choice?

Use project evidence for facts. Reopen a settled decision only when new evidence, a changed constraint or concrete friction undermines its rationale. For materially different alternatives, show what decides between them. A local reversible choice may need only a brief recommendation.

For example, if the contract defines a conversation ID as an opaque, nonblank string, preserve it as supplied. Requiring a UUID would exclude valid IDs. If several callers independently decide when to clear the ID after a failure, compare where that recovery policy should live.

## Could someone build this without the author?

Before declaring a draft ready, identify missing decisions where a reasonable guess could break a contract or cause material rework. Resolve project facts yourself. Leave reversible implementation choices to the builder.

Deliver the design or recommendation with material assumptions. If user intent still decides a consequential choice, lead with the most important question and explain how the answer changes the plan.
