# Maintaining Project Documents

Use when implementation changes maintained project facts, uncovers a design mismatch, or leaves durable findings.

## Route durable facts to their owner

| Fact or change | Maintained owner |
|---|---|
| Requirements, observable behavior, acceptance, chosen design | Current spec or design doc |
| Consequential architectural choice and rationale | Existing ADR |
| Domain definition, canonical name, or alias | Owning glossary or context file |
| Stable constraint, setup, or operating rule | Project guidance or ops docs |
| Progress, blockers, sequencing, temporary workarounds | Active plan or task record |
| Behavioral invariant or regression | Code and tests (plus docs when readers need it) |

Honor the project's defined role for `CONTEXT.md`. Link to the single owner instead of duplicating changing facts across files.

## Reconcile mismatches honestly

- If code disproves a design assumption, surface the mismatch and its impact. Never silently edit specs, public behavior, or accepted constraints to legitimize accidental code.
- Propagate authorized renames across code, tests, and maintained docs (applying compatibility rules to published contracts). Refresh maintained indexes, diagrams, and moved-path links after structural moves.
- Preserve historical rationale and evidence; date authorized factual corrections to historical notes. Reserve ADRs for consequential choices and follow local supersession rules.

## Keep state dimensions separate

Update only the state actually changed—do not clone a status table into every doc:
- Code existing updates delivery progress, not decision acceptance.
- A passing check verifies its stated scope, not runtime acceptance.
- Blocked or unrun checks stay blocked/unrun.
- Later changes can mark prior evidence `stale` without deleting historical results.

If legacy metadata conflates these states, split it cleanly within write scope or report the ambiguity when outside scope. Always obey explicit read-only and file-only limits; never trigger unrelated repo-wide template churn.
