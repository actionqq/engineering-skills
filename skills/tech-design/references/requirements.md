# Requirements and Decision Dependencies

Use when ambiguity would change observable behavior, scope, or acceptance.

## Establish the delta and whole

- Name the caller/user, problem, target outcome, and explicit non-goals.
- Read existing code before specifying replacements; keep **current behavior**, **existing promises**, and **proposed changes** distinct.
- Describe added, changed, removed, and intentionally unchanged behavior, then verify the resulting whole is consistent. Reuse the active design as the single source of truth.

## Resolve decision frontiers efficiently

Map prerequisites before asking questions; investigate code/API facts directly instead of interviewing the user:

- **Fact** → verify in code, docs, data, or a quick probe.
- **Business choice** → present options + consequences; ask only when the missing constraint materially changes observable behavior or acceptance.
- **Reversible implementation detail** → decide within scope and log the ruling.
- **Assumption** → state its impact and what observation would invalidate it.

**Batch same-frontier choices:** when multiple independent business decisions share settled prerequisites, ask them together in one numbered round, then recompute newly unblocked dependent choices. Keep choices whose answer depends on an unresolved choice out of the current round. Stop clarifying once material behavior and acceptance are unambiguous.

## Specify observable behavior and acceptance

- Define preconditions, action, state changes, side effects, and rejection/recovery paths. For stateful flows, specify who may act, allowed states, terminal states, and retry/partial-success semantics.
- *Example:* "support retry" for payments is underspecified—state whether replay can double-charge, how a committed result is fetched after response loss, and whether a mismatched payload with the same key is rejected.
- Turn vague non-functionals (latency, scale, reliability) into agreed measurable targets or mark them unresolved—never invent fake numbers.
- Tie every important requirement to a distinguishing example or measurable acceptance condition (independent of private class structure). Use stable requirement IDs only when multi-session traceability needs them.
- Preserve decision-bearing interface or state snippets from prototypes with their status (`proposed` / `accepted`); never paste an entire demo.

## Maintain design lifecycle honesty

- Use [Default document lifecycle](domain.md#default-document-lifecycle). Clarify legacy templates that conflate review, acceptance, implementation, and verification within scope.
- Review approval ≠ stakeholder acceptance; link separate plans and verification evidence. When requirements shift, mark only affected prior review/test conclusions as needing reassessment while preserving historical dates and results.
