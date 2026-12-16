---
name: tech-design
description: Use when defining or revising software behavior, domain models, technology choices, API/event contracts, runtime failure behavior, module boundaries, frontend architecture, or governing ADRs and design documents.
---

# Software Design

Turn the problem into concrete, verifiable decisions an implementer can build and a reviewer can check. Preserve accepted decisions and authorized scope; treat questions or suggestions as inputs to evaluate, not orders to reverse prior designs. Authoring or restructuring an Agent Skill belongs to Skill development, not this workflow.

## Load only the references matching the open question

| Open question | Read |
|---|---|
| Intended behavior, scope, decision dependencies, or acceptance | [Requirements](references/requirements.md) |
| Concepts, domain states, invariants, or durable ADR status | [Domain and decisions](references/domain.md) |
| Adopt, adapt, build, defer, or keep current technology | [Technology choices](references/selection.md) |
| Module responsibilities, caller burden, seams, or shared state | [Architecture and module depth](references/architecture.md) |
| Published APIs, events, schemas, compatibility, or retries | [Published interfaces](references/contracts.md) |
| Multi-process failure windows, durability, async replay, or load | [Runtime behavior](references/systems.md) |
| Multiple costly-to-reverse interface shapes | [Competing designs](references/alternatives.md) |
| Source layout, dependency direction, or structural migration | [Structure and migration](references/structure.md) |
| Frontend routes, UI/state ownership, or client/server bundle boundaries | [Frontend structure](references/frontend.md) |
| Organizing a maintained design doc, ADR, or context artifact | [Design documentation](references/documentation.md) |

## Core rules

- **Test the current design first.** Read project instructions, active designs, ADRs, and enough code to separate *current behavior* from *intended behavior*. Keep the existing approach if it satisfies the scenario; otherwise compare a direct change at the current owner against alternatives and state the decisive trade-off plus what evidence would flip it.
- **Investigate facts; ask only for true business choices.** Separate verified facts, requirements, assumptions, and decisions. Settle empirical technical forks with a cheap code probe or throwaway prototype rather than debating them in prose; leave reversible internal details to implementation (log autonomous rulings in your reply, not as permanent spec rules), and pause only for missing business constraints that materially change the outcome, destructive scope changes, or conflicts with a governing decision.
- **Respect mode and artifact boundaries.** Keep assessment-only requests read-only and design-only tasks out of production code. When authoring or revising a design, edit the requested/existing artifact in place rather than spawning duplicates. Keep detailed task ordering in the plan, avoid prewriting production classes or full tests inside a design, and link delivery/verification records rather than cloning status models.
- **Preserve decision authority and handle review feedback with discipline.** Recommendations and external reviews never grant decision authority. Check every review finding against the document, requirements, code evidence, and accepted decisions; accept and revise, reject with reason, defer with named constraint, or ask for missing evidence. Keep per-finding dispositions in the review thread/reply, consolidate accepted revisions into the design prose in place instead of appending patch layers, and reopen shape comparison ([Competing designs](references/alternatives.md)) if the design only survives through repeated exceptions or patches.
- **Audit consistency and enforce a real done bar.** Check terminology, lifecycles, ownership, failure paths, compatibility/migration, and acceptance for contradictions, surfacing conflicts with governing decisions instead of silently rewriting their owner. Keep design readiness, implementation, and runtime acceptance separate. Mark `DONE` only when material behavior and acceptance are unambiguous enough to implement without inventing consequential requirements; unresolved governing conflicts, unknown required gates, or blocking business choices require `BLOCKED` or `NEEDS_CONTEXT`.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Decision & rationale:** chosen approach, decisive trade-offs, affected contracts/ownership, and verification path (or updated artifact path)
- **Unresolved blockers / rulings:** what can proceed now, what waits on evidence/decisions, and reversible rulings made
