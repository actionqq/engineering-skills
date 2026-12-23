---
name: diagnose
description: "Use for root-cause investigations, intermittent failures, unexplained regressions or repeated unsuccessful fixes."
---

# Diagnose

Diagnosis alone is read-only. Compare the exact symptom and affected version with expected behavior and a nearby working case.

## Locate the fault

The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.

A lookup can legitimately find no record. A missing tenant ID after mandatory resolution calls for tracing where it was lost. Preserve required validation at trust boundaries.

Each hypothesis must be **falsifiable**: state the prediction it makes. Choose the cheapest observation that separates plausible causes. For unclear, intermittent or cross-component failures, use [Reproduction and tracing](references/reproduction.md). Separate trace evidence from predictions needing live checks.

When fixes keep failing or move the symptom elsewhere, [attack the premise](references/premise.md).

## Repair and verify within scope

Use [TDD bug fix](references/tdd.md) for requested TDD or regression tests and for authorized repairs with a required or practical test. Test-only requests leave production code unchanged.

For authorized repairs, correct the first wrong decision while preserving nearby contracts. When evidence refutes a hypothesis, revert what it motivated. Remove only your own unsupported changes and temporary probes.

Verify on the same surface. "Inconclusive" or wrong-surface is not a pass. Flag it. Unit tests show branch behavior, not bug absence. Replay the original scenario and nearest valid case. Report the cause, evidence and verification gaps.
