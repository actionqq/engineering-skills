---
name: tech-design
description: "Resolve requirements, compare architectures and technologies, or write and revise a technical design."
---

# Technical design

Start with the outcome, affected users or callers and settled constraints. For existing behavior, trace one path through code, tests or contracts. Distinguish current behavior from the requested change. For new work, start with an observable example.

## What remains undecided?

- Competing interpretations or terms → [find the example where they diverge](references/requirements.md).
- Repeated state checks or invalid combinations → [model the domain](../seven-mode/principles/model-the-domain.md).
- Architecture, ownership, interface or technology → [compare boundaries and costs](references/codebase-design.md).
- Restriction that could exclude a valid caller → [check the contract](../seven-mode/principles/respect-the-contract.md).
- Race, interaction or numerical invariant → [choose a discriminating example](../seven-mode/references/test-design.md). Specify what would settle acceptance within the design scope.
- Incoming review or conflicting proposals → [verify the problem](references/feedback.md), then [weigh the remedy](../seven-mode/principles/justify-complexity.md). Repeated failures → [challenge the premise](../seven-mode/principles/challenge-the-premise.md).
- Writing or revising a document → [update the owning decision](references/decisions.md). Check that its reasons and limits survive.

## What would reverse the choice?

Use project evidence for facts. Reopen a settled decision only when new evidence, a changed constraint or concrete friction undermines its rationale. For materially different alternatives, show what decides between them. A local reversible choice may need only a brief recommendation.

## Could someone build this without the author?

Before declaring a draft ready, identify missing decisions where a reasonable guess could break a contract or cause material rework. Resolve project facts yourself. Leave reversible implementation choices to the builder.

Deliver the design or recommendation with material assumptions. If user intent still decides a consequential choice, lead with the most important question and explain how the answer changes the plan.
