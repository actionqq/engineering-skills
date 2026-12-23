# TDD Bug Fix

Required tests take precedence over cost. Distinguish inability to write a test from inability to run it. Explain the blocker and leave the requirement open even with substitute evidence.

## Choose where to test

A correct seam is one where the test exercises the **real bug pattern** as it occurs at the call site. If the only available seam is too shallow (single-caller test when the bug needs multiple callers, unit test that can't replicate the chain that triggered the bug), a regression test there gives false confidence.

For example, if a late response overwrites a newer selection, exercise both requests through the owner of that selection. A test of the response parser alone misses the ordering bug.

## Prove the regression

**Write the failing test first.** Add the smallest focused test that would have caught the bug. The test should encode intended behavior, not mirror the current implementation. Run it before fixing. Confirm it fails for the intended reason. If it passes or fails for an unrelated reason, check the setup and whether the bug still exists on this revision. Never manufacture a failure.

Stop after the observed result for a test-only request. After an authorized fix, rerun the regression test. Confirm the test now passes. Report both observations. If failing-before evidence could not be demonstrated, state why and describe the closest regression check used instead.

- Do not weaken existing assertions unless the expected behavior has genuinely changed and the reason is clear.
- If the bug is flaky, make the test deterministic where possible and document the signal being locked down.

## If an optional test is impractical

Prefer no new test over a bad test. A bad test is one that mostly tests mocks, encodes current implementation details, depends on timing or unrelated global state, needs expensive infrastructure for a small fix, or would be deleted immediately after proving the fix.

If a useful test is impractical (unclear reproduction, production-only state, broad harness setup or unrelated fixture churn), use the closest check that exercises the same failure, such as a targeted script, manual replay, browser check or log assertion.
