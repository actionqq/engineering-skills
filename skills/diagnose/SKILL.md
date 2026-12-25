---
name: diagnose
description: "Use to trace a fault, reproduce an intermittent failure or investigate regressions and failed fixes. For error meanings, likely causes or answers clear from existing evidence, respond directly even if the symptom recurs."
---

# Diagnose

Diagnosis alone is read-only. Stop when the evidence answers the user's question. State what it establishes and what remains uncertain. A trace showing an older response overwriting a newer one explains why stale results appeared. To locate the defect, trace where the application accepted that response.

## Locate the fault

For root-cause investigations and repairs, compare the exact symptom and affected version with expected behavior and a nearby working case.

The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.

A lookup can legitimately find no record. A missing tenant ID after mandatory resolution calls for tracing where it was lost. Preserve required validation at trust boundaries.

Each hypothesis must be **falsifiable**: state the prediction it makes. Choose the cheapest observation that separates plausible causes. Use [Reproduction and tracing](references/reproduction.md) when the distinction matters to the answer and existing evidence cannot settle it. Separate trace evidence from predictions needing live checks.

When fixes keep failing or move the symptom elsewhere, [attack the premise](references/premise.md).

## Repair and verify within scope

Use [TDD bug fix](references/tdd.md) for requested TDD or regression tests and for authorized repairs with a required or practical test. Test-only requests leave production code unchanged.

For authorized repairs, correct the first wrong decision while preserving nearby contracts. When evidence refutes a hypothesis, revert what it motivated. Remove only your own unsupported changes and temporary probes.

After a repair, verify on the same surface. "Inconclusive" or wrong-surface is not a pass. Flag it. Unit tests show branch behavior, not bug absence. Replay the original scenario and nearest valid case. Report the cause, evidence and verification gaps.
