# Bug fix

1. **Establish the failure.** Preserve the original scenario and a nearby working case. If the cause is unclear, [reproduce on the affected path](../../diagnose/references/reproduction.md) where possible. For external effects, [check replay safety](../../principle-safe-replay/SKILL.md) first. State any limits on the evidence before the change.
2. **Locate the first wrong decision.** If attempts fail alike, test their common premise before trying another repair.
3. **Repair within scope.** For optional coverage, [weigh the protection gained](../../principle-test-behavior/SKILL.md). A focused replay may suffice. For TDD or a regression accompanying the fix, [reuse or establish the failing result](../../diagnose/references/tdd.md#prove-the-regression) before correcting the cause.
4. **Verify both cases after repair.** Replay where safe. For a timeout, inspect effects across attempts. A clean response can hide duplicate work.

**Finish** with the before and after observations and any gaps in verification.
