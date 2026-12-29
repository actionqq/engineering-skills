# Regression and TDD

Required tests take precedence over cost. Distinguish inability to write a test from inability to run it. Explain the blocker and leave the requirement open even with substitute evidence.

## Choose where to test

A correct seam is one where the test exercises the **real bug pattern** as it occurs at the call site. If the only available seam is too shallow (single-caller test when the bug needs multiple callers, unit test that can't replicate the chain that triggered the bug), a regression test there gives false confidence.

For example, if a late response overwrites a newer selection, exercise both requests through the owner of that selection. A test of the response parser alone misses the ordering bug.

## Prove the regression

**Requested TDD.** When the behavior is still taking shape, drive one observable change through a failing test and a minimal implementation. Let the result guide the next case. Writing the whole suite up front can lock tests to an imagined interface. A settled decision table can still be checked with parameterized cases.

**Before repair.** For TDD or a regression accompanying a fix, establish that the check fails for the intended reason.

- **Existing failing test** → reuse a [matching failure record](../../seven-mode/principles/match-evidence.md#can-you-reuse-a-previous-result) across sessions. Honor explicit reruns and any fresh run required by the requested TDD process or a project gate.
- **No matching record for this version of the test** → run the smallest relevant check before the fix. A failure recorded before adding an assertion cannot show that the new assertion catches the bug.

If the check passes or fails for an unrelated reason, check the setup and whether the bug still exists on this revision. Never manufacture a failure.

**Test only** → report the observed result and stop. An already repaired path can legitimately pass on the first run.

**After an authorized fix**, rerun the regression test. Confirm the test now passes. Report both observations. If failing-before evidence could not be demonstrated, state why and describe the closest regression check used instead.

- Do not weaken existing assertions unless the expected behavior has genuinely changed and the reason is clear.
- If the bug is flaky, make the test deterministic where possible and document the signal being locked down.

## If an optional test is impractical

Prefer no new test over a bad test. A bad test is one that mostly tests mocks, encodes current implementation details, depends on timing or unrelated global state, needs expensive infrastructure for a small fix, or would be deleted immediately after proving the fix.

If a useful test is impractical (unclear reproduction, production-only state, broad harness setup or unrelated fixture churn), use the closest check that exercises the same failure, such as a targeted script, manual replay, browser check or log assertion.
