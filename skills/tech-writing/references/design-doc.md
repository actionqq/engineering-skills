# Technical Design Documents

Use the repo's existing design, RFC, or spec template first; fall back to this structure only when none exists.

## Match the document's job

- **RFC / proposal (decision open):** surface criteria, credible options, trade-offs, and the unresolved choice.
- **Technical design (decision made):** lead with the chosen design—do not narrate meeting history or abandoned drafts; keep rejected alternatives only when a future reader would otherwise reopen them.
- Keep detailed task sequencing in the work plan; the design states prerequisites, migration phases, and what verification must prove.

## Lean default structure (no empty headings)

Core sections:
1. **Context & current state** — what exists, what falls short, constraints.
2. **Goals & non-goals** — exact scope and adjacent work excluded.
3. **Chosen approach & key decisions** — mechanism, owners, contracts, decisive trade-offs.
4. **Failure & verification semantics** — key failure/recovery behavior and acceptance proof.
5. **Risks, blockers & open items** — only unresolved items blocking implementation, rollout, or acceptance.

Add conditional sections **only** when they hold real decisions: architecture/data flow, domain/data model, APIs/events/compatibility, state/concurrency/idempotency, security/privacy, perf/scale, observability, migration/rollback, or key rejected alternatives.

## Keep it implementable without prewriting code

- Specify caller-visible contracts, ownership, states, invariants, failures, and compatibility. Use diagrams, types, payloads, or short pseudocode where prose is ambiguous; avoid pasting full classes, test suites, or file-by-file tasks that drift immediately.
- **Carry prototype decisions faithfully:** retain decision-bearing state transitions, schemas, or selected defaults with their source, assumptions, and actual status (`proposed` / `accepted`); separate them from incidental mock data and demo scaffolding, and flag any unresolved discrepancy with governing docs.
- Keep tense and status honest (planned ≠ implemented; unresolved ≠ filled with filler). Keep contracts, diagrams, and links consistent across edits; if a draft proposes replacing a governing ADR, note the conflict and leave the ADR's status unchanged unless superseding it is explicitly authorized in scope.
