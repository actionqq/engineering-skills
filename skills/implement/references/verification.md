# Verification Before Completion

Use when claiming a build, regression fix, end-to-end flow, acceptance readiness, or delegated integration is verified.

## Match evidence to the claim

Run the narrowest fresh check after the final relevant edit, inspect full output and exit status, and state exact scope. Prior runs, summaries, static reads, or weaker checks never prove stronger claims.

| Claim | Minimum evidence |
|---|---|
| Unit tests pass | Relevant test command ran post-edit with zero failures |
| Build succeeds | Actual build command succeeded |
| Regression is fixed | Targeted check fails before the fix (where baseline allows) and passes after |
| Behavior works end to end | Real runtime path exercised in a representative environment |
| Requirements are met | Each acceptance item checked against the final artifact (tests alone are insufficient) |
| Delegated work is integrated | Resulting diff inspected and relevant checks run independently |

## Size verification by risk

- Keep checks focused while impact is local; broaden for shared contracts, integration paths, or failure paths whose behavior could shift.
- **Regression checks for bugs:** start from an existing test, command, or user flow. Add a new test only when current checks miss the defect and a faithful test is practical; if a test would rely on brittle mocks or heavy fixtures, use the closest executable check and state its limits. Confirm the check fails on the baseline for the intended reason when a safe baseline is available (a check passing on both baseline and fix proves nothing); otherwise state pre-fix failure was not verified.
- Exercise real boundaries for concurrency, persistence, serialization, or external I/O—or explicitly report the substitute gap. Use property/mutation tests where example tests leave real input-space risk.
- Inspect the final diff for accidental scope and missed callers. Separate behavioral failures from harness/environment errors, list any unavailable, flaky, or skipped checks with their impact on the conclusion, and never convert missing evidence into a pass.
