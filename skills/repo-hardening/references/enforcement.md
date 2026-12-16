# Enforcement and Proof

Use once recurrence evidence confirms an active failure class, to calibrate the search, trace existing checks, pick the strongest proportionate layer, and prove the guardrail on real past mistakes.

## Calibrate the class search

- Calibrate queries against a confirmed historical mistake, then vary one dimension at a time (identifier, operation, import path) along the real propagation route.
- Inspect harmless lookalikes to define what enforcement must allow, and record the search boundary so unexamined paths are not mistaken for covered.

## Choose the strongest proportionate surface

Pick the highest layer whose cost and blast radius fit the recurrence, without relying on human or agent memory:

| Root problem | Strongest owning layer |
|---|---|
| Multiple valid-looking paths or duplicate owners | Architecture, API shape, visibility, or deleting the obsolete internal path |
| Invalid state combinations | Types, constructors, schemas, or explicit domain models |
| Mechanically detectable forbidden change | Lint, dependency boundary rule, static check, or CI gate (error message names the supported alternative) |
| Repetitive error-prone setup or transform | Canonical helper, generator, codemod, or script |
| Observable behavioral regression | Focused behavior or contract test |
| True context-dependent judgment | Concise maintained guidance, Agent Skill, or review criterion |

- **Trace existing checks end to end before adding new ones.** Run a known mistake through the standard local command *and* the PR/CI workflow that invokes it. If a local rule already catches the mistake while CI skips that package or ignores exit codes, fix the wiring and replay both invalid and valid cases. Local detection is not merge prevention without CI enforcement proof.
- **Stop at the owning closure.** If deleting an obsolete entry point closes the faulty route and supported callers work, stop there; add a second gate only for remaining bypasses.

## Prove the guardrail on the real mistake

For proposals, name the replay cases; for applied guardrails, run them where feasible:

1. Reproduce or construct a faithful form of the real past mistake.
2. Prove the guardrail rejects the mistake *and* plausible bypasses (e.g., switching SDK or import path on an import boundary—blocking one package name does not enforce dependency direction).
3. Prove valid paths near the boundary still pass.
4. Exercise the check where contributors actually hit it (including CI when CI is the gate).

Toy regex checks with no real policy contract or unexecuted warnings do not prove prevention; state limits explicitly if faithful replay is unavailable.

## Delete obsolete compensating prose

Once structure, types, lint, or CI owns the invariant, delete or trim old warnings that only compensated for the weak boundary. Keep only concise rationale or navigation maintainers still need.
