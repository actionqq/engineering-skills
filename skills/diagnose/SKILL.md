---
name: diagnose
description: Use when investigating software failures, intermittent bugs, failing tests, or performance regressions where the root cause is uncertain, initial theories conflict with evidence, or prior patches failed.
---

# Evidence-Based Debugging

Trace the causal path from trigger to symptom with discriminating evidence, then fix and verify only when fixes are authorized.

## Load only what the bug needs

| Condition | Read |
|---|---|
| Missing, flaky, slow, order-dependent, or performance feedback loop | [Reproduction and observability](references/reproduction.md) |
| Failures crossing call chains/components, surviving repeated fixes, or needing sibling-instance search | [Tracing and hypothesis tests](references/tracing.md) |

## Core rules

- **Establish the exact failure first.** Record expected behavior (verified against current designs/ADRs before changing any contract), exact symptom, triggering input, revision, and environment. Separate the user's bug from secondary errors hit during investigation.
- **Reproduce before guessing.** Build the smallest reliable loop (failing test, minimal call, replay, or controlled schedule) that reproduces the real symptom while preserving original conditions. Record the baseline rather than relying on memory.
- **Test discriminating predictions one variable at a time.** For each hypothesis, state what observation confirms or refutes it, run the cheapest informative probe, and update when contradicted. Never stack patches whose effects cannot be separated.
- **Fix the root cause, not the crash site.** When fixes are authorized, repair the first decision that breaks the contract. Add a downstream guard only when the state is legitimate or another reachable path bypasses the fix. Add or reuse a regression check that distinguishes broken from fixed.
- **Handle missing repro and mitigations honestly.** Without reproduction, continue source/artifact analysis but label causal claims by their support and name the next missing observation. Record temporary mitigations separately from root-cause fixes.
- **Rerun the real scenario and protect scope.** Stay strictly inside authorized files (diagnosis-only stays read-only, including docs). Rerun the original scenario after the fix; if it cannot be exercised, report the narrower check explicitly as partial verification. A single quiet run never proves an intermittent bug is fixed. Remove temporary probes you added, update affected maintained docs when authorized, and separate baseline failures or blocked checks from the fix result.
- **Keep probes safe and do not stall on reversible calls.** In diagnosis-only mode, restrict probes to read-only inspection or an isolated copy; when file edits are authorized, make reversible investigation calls autonomously and log rulings. Pause only for destructive actions, security/secret boundaries, production instrumentation, external side effects, unresolvable ambiguity, or a real contradiction with a governing design.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Causal chain:** trigger → violated assumption → propagated state → symptom (with evidence strength)
- **Experiments & fix:** probes run, actual observations, and applied change or mitigation (if authorized)
- **Verification & limits:** commands/scenarios rerun, residual uncertainty, and any reversible rulings made
