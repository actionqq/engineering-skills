---
name: work-plan
description: Use when organizing software work into unresolved decisions or verifiable delivery units, decomposing features, sequencing wide migrations, or recovering and updating an existing execution plan.
---

# Engineering Planning

Make the next executable work, its prerequisites, and its verification explicit. Start from the current request, governing decisions, actual files, and observed progress rather than assuming work is unstarted.

## Load when decomposition or coordination is non-trivial

Read [Delivery and migration planning](references/delivery.md) for multi-unit slicing, independently executable task briefs, parallel write isolation, wide migrations, or replanning.

## Core rules

- **Surface blockers before fabricating tasks.** When key choices are unresolved, list each open decision, what it blocks, known constraints, and how to resolve it. Investigate discoverable facts directly; already-unblocked work can proceed when authorized.
- **Use the lightest useful artifact.** Small bounded edits need no plan file; related steps handled together need only a short checklist; reserve standalone task briefs for units requiring independent handoff, resumption, or context isolation.
- **Plan outcomes and checks, not code drafts.** Link governing designs and contracts instead of copying them or prewriting full classes/tests. Put required doc updates inside the affected unit's acceptance criteria—never create a separate "docs phase".
- **Separate write targets before parallelizing.** Instructions are not concurrency control: only mark units parallel when dependencies, mutable files/state, and harness support allow disjoint write targets or isolated checkouts, and name who runs integration checks. A plan is not authorization to launch agents or publish external tickets.
- **Track delivery and verification separately.** Use clear states where needed: delivery (`not-started`, `in-progress`, `blocked`, `implemented`) and verification per criterion (`not-run`, `passed`, `failed`, `blocked`, `stale` + evidence/blocker). Assignment ≠ implementation ≠ verification. When code or design shifts, update dependencies and mark only affected verification `stale`.
- **Match execution scope.** Stop at the plan for planning-only requests; continue into implementation when planning was only a step in an authorized build. Pause only for destructive actions, external publishing, security/secret boundaries, or unresolved irreversible decisions (product or architectural); decide reversible planning details and log rulings.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Plan / checklist:** open decisions (if any), ordered/parallel units with prerequisites, write boundaries, and verifiable acceptance
- **Next action:** next executable unit (starting point + integration checks for a cold-start executor), or the blocking decision/investigation if none is ready
- **Assumptions / rulings:** unresolved constraints and reversible choices made
