---
name: tech-design
description: "Use for unresolved requirements or technical choices, improving software architecture, designing domain models and interfaces, or writing, revising or condensing a technical design."
---

# Technical Design

Identify the outcome, affected users or callers, and constraints already settled. For existing behavior, trace a representative path through code, tests or contracts. Separate what happens today from what should change. For new work, start with an observable example.

Read only the branches that affect this decision.

- Ambiguous requirements, terms or competing interpretations → [Behavior and language](references/requirements.md).
- Repeated state checks or invalid combinations → [Domain modeling](references/domain-modeling.md).
- Architecture improvement, responsibility, interface or technology choices → [Codebase design](references/codebase-design.md).
- Incoming review, conflicting proposals or repeated revisions → [Evaluate feedback](references/feedback.md). Verify the problem and judge the proposed remedy separately.
- Writing or revising a design document → [Keep decisions clear](references/decisions.md). Update the current design in place and verify that the reasons and limits of each decision survive.

Use project evidence for facts. Respect existing decisions until new evidence, a changed constraint or concrete friction undermines their rationale. When alternatives differ materially, show what decides between them and what would reverse the choice. A local reversible choice may need only a brief recommendation.

## Check readiness for implementation

For a design intended for implementation, run this internal check once a draft exists, before declaring it ready. Imagine planning the work without access to the author.

Report only the questions you'd still need answered before you could plan
this well: places where you'd have to guess and a wrong guess would
matter. For each, give the question and why the answer changes the plan.
Rank them by importance.

Skip anything the document explicitly leaves to the builder, and anything
you could reasonably decide yourself. Skip nitpicks about wording.

Resolve project facts yourself. Ask only about consequential choices that depend on user intent. Once behavior, constraints and an acceptance example suffice to plan, give the recommendation and material assumptions in the user's language. Stay within the requested writing and implementation scope.
