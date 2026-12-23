# Compare candidates

## Set the decision before seeing answers

- **First pass** works when any verified answer suffices, such as a minimal reproduction. Check it against the agreed failure signature. Arrival alone proves nothing.
- **Rank all** when the user wants a comparison. Report each option against the same criteria and identify missing candidates.
- **Best-of** when the user needs one coherent result. Select a base and integrate only improvements that survive verification.

Every candidate gets the same prompt, so the prompt is the contract. Share inputs, constraints and acceptance examples. Isolate attempts. For distinct directions, specify which assumption may vary.

For example, with `tech-design`, ask each worker to trace a checkout retry through the existing callers and its proposed boundary. Where is the original payment key preserved? What can a caller safely do after a timeout? Compare designs on duplicate charges, caller responsibilities and migration cost. A smaller API that loses the key fails the contract.

## First pass

The first verified match to the original acceptance criteria ends only that race. Skip scoring and waiting for its other candidates. Other required slices and integration checks still apply.

Cancel or notify remaining contenders when safe, authorized and supported. Report active attempts. Keep their writes isolated and leave their workspaces untouched until ownership is confirmed. Never let a late return overwrite the winner. Recheck if new evidence undermines it.

## Rank all or best-of

Set criteria before dispatch. Collect independent results and rationales, including rejected alternatives. Identify missing comparisons.

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel. If an independent assessment disagrees, test disputed assumptions. Read both rationales before deciding. A comparison alone ends here.

For synthesis, exclude options that violate required constraints. If none qualifies, explain the gap. Pick the base a future maintainer can extend most easily without breaking invariants. When tied, prefer the cleaner boundary or smaller API.

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Rework each useful idea in the chosen design so its assumptions still hold. Don't paste mechanically. Resolve differing facts or requirements before treating divergence as a tradeoff.

Replay the original acceptance examples on the combined result and explain the decisive tradeoff.
