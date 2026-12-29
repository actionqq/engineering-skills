---
name: diagnose
description: "Trace a failure to its cause, distinguish competing explanations and verify a repair."
---

# Diagnose

**Explanation only** → answer from the available evidence and stop when it settles the question. Diagnosis alone is read-only. State what remains uncertain.

An older response overwriting a newer one explains stale results. Locating the defect requires tracing where the application accepted that response.

## Where did behavior first diverge?

For investigation or repair, compare the exact symptom and affected version with expected behavior and a nearby working case.

- Legitimate state → handle it where it was mishandled.
- Impossible state → [trace the first wrong decision](../seven-mode/principles/fix-root-causes.md) back to its producer.

Each hypothesis must be **falsifiable**: state the prediction it makes. Choose the cheapest observation that separates plausible causes. Distinguish trace evidence from predictions needing live checks.

- Existing evidence cannot settle a material difference → [reproduce and trace](references/reproduction.md). For external effects, isolate the replay. Before a live retry, [check authorization and prior effects](../seven-mode/principles/safe-replay.md).
- Repeated failures at the same gate → [challenge the shared premise](../seven-mode/principles/challenge-the-premise.md).
- Symptom moves elsewhere → [reconsider the boundary](references/premise.md).
- No current owner can enforce the rule → [compare designs](../tech-design/references/codebase-design.md) before proposing broader changes.

## What needs protection?

- Before adding a test → [identify the uncovered failure](../seven-mode/principles/test-behavior.md).
- Mock, event order, interaction or numerical result → [choose a distinguishing observation](../seven-mode/references/test-design.md).
- Requested TDD, required tests or a regression accompanying a repair → [Regression and TDD](references/tdd.md).

Test-only requests leave production code unchanged.

## Repair within scope

**Authorized repair.** Correct the first wrong decision while preserving nearby contracts. When evidence refutes a hypothesis, revert what it motivated. Remove only your own unsupported changes and temporary probes.

**Verify on the same surface.** "Inconclusive" or wrong-surface is not a pass. Flag it. Unit tests show branch behavior, not bug absence. Replay the original scenario and nearest valid case where safe and authorized.

Failed or partial checks, prior results or handoff → [check and share the evidence](../seven-mode/principles/match-evidence.md). Report the cause, evidence and verification gaps.
