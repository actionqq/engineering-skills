# Safe Refactoring

Use for behavior-preserving restructuring, module moves, dependency inversion, or consolidating repeated policy.

## Pin what must stay unchanged

- Identify public callers, return values, error propagation, retries, fallbacks, ordering, resource lifetime, persisted formats, and performance—including degraded paths (a refactor that starts propagating a previously caught timeout is a regression).
- Characterize unprotected behavior with tests before moving structure. Distinguish legacy bugs from intended requirements: neither freeze a known bug into spec nor silently fix it outside scope.
- If a hard-coded dependency blocks observation, introduce the smallest seam first (see [Dependency fidelity](fidelity.md) if a substitute is needed).

## Pick changes that remove real burden

Start from concrete friction (a rule edited in multiple places, hidden writes, convoluted caller dispatch). Derive cheap read-consistent values (`hasSelection` from selected items); give distinct facts (e.g., last server-acknowledged value) one clear writer.

| Observed friction | Candidate move | Guard before applying |
|---|---|---|
| Deep nesting hides normal path | Guard clauses or named decision | Preserve evaluation order, side effects, cleanup, error precedence |
| Repeated business rule | Move rule to its owner and reuse | Verify sites share the same contract and reason to change |
| Callers rebuild valid states / repeat dispatch | Tighten type/interface boundary | Keep external validation and fallback; cut caller work without adding a new translation layer |
| Pass-through wrapper chain | Inline the forwarding layer | Keep boundaries owning auth, recovery, compatibility, or observability |
| Logic tangled with I/O | Separate calculation from orchestration | Preserve resource lifetime, transactions, ordering, and error meaning |

- **Counterexample (shared import policy):** CLI and HTTP both parse, validate a full batch, and save atomically → move parsing/validation/transaction into one shared import owner while auth and HTTP/CLI formatting stay at their edges. **Edge that flips it:** if CLI allows partial imports while HTTP promises all-or-nothing, share only parsing—never merge conflicting persistence contracts behind boolean flags.
- Leave code alone when a reshape merely trades one clear form for another or shifts burden into config/adapters. Prove speedups by measurement, not aesthetics.

## Change one kind of thing at a time

- Separate behavior changes, responsibility moves, dependency inversion, and mechanical file moves; verify after each slice.
- **Cutover vs coexistence:** for internal APIs where all callers can switch together, migrate every caller and delete the old API in the same change. When versions or stored data must coexist, keep temporary adapters only with an explicit retirement condition.
- For package moves, verify module roots, exports, globs, build contexts, and route/startup registration—compilation alone does not prove layer correctness.

## Prove preservation and net simplification

- Preserve meaningful tests before replacing implementation-coupled ones; report baseline failures separately.
- Measure simplification across the **whole affected path** (caller obligations, adapters, config, state), not single-file line counts.
- Reconcile affected package indexes, diagrams, docs, and links for moved responsibilities while keeping historical ADR rationale intact.
