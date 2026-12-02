# Tracing and Hypothesis Tests

Use when the symptom surfaces far from the faulty decision, spans components, survives repeated patches, or needs a bounded sibling-instance search.

## Trace backward to the origin

- Start from the bad value, state, ordering, or resource error at the failure site and walk callers backward: who produced it, where it changed, which assumption broke first, and what selected that path.
- *Example:* a filesystem op runs in the source root due to an empty `cwd`. Catching the final IO error hides the bug; trace why `cwd` was empty (e.g., setup read before init) and fix that lifecycle bug. Add boundary validation where an interface is independently exposed rather than duplicating guards in every helper.
- Across boundaries, check both sides (wire payload, effective config, identity, before/after state, transaction result, error mapping) without dumping secrets.

## Compare working cases and test predictions

- Diff failing vs truly comparable working cases (revision, input, order, dependency version, ownership, timing).
- State a falsifiable prediction per candidate cause and run the highest-information cheap probe first. Test one variable at a time and discard refuted theories immediately.

## Break failed-patch loops (Attack the Premise)

- When patches add no new information, verify the check observes the right symptom, environments match, no baseline failure interferes, and no hidden shared state corrupts runs.
- **Attack the shared premise.** If two or more fixes sharing one premise fail the same gate, stop patching—state that premise explicitly and test or measure it directly (e.g., actor skew, real runtime config, dependency behavior, lifecycle state). Do not jump to "the architecture is wrong" from a fixed retry count.
- Keep temporary mitigations (restarts, retries, timeouts, fallbacks) separate from root-cause fixes, and verify they do not introduce duplicate side effects or resource leaks.

## Search for sibling instances when justified

Run a bounded search after confirming a bug when requested or when copied logic / shared API misuse makes siblings likely:

1. **Calibrate first.** Define the violated contract and run the search against the known faulty instance (or its prior faulty commit). If the query misses the known bug, fix the query before trusting zero hits.
2. **Widen one dimension at a time** (identifiers, operation shape, related APIs) matched to propagation scope (siblings for copy-paste; callers across modules for API misuse).
3. **Check real protections at every hit.** Trace inputs, callers, types, validation, locks, and transactions—two similar read-then-write blocks do not share a race if one runs inside a protecting transaction. Separate reachable defects from latent concerns.
4. **Stop when signal drops.** Report confirmed siblings, key exclusions, and search limits. Findings do not expand authorized fix scope automatically.

## Close the causal chain

Connect trigger → violated assumption → propagated state → symptom, confirm the repair breaks that chain and the regression check catches reintroduction, rerun the original scenario after the fix (if it cannot be exercised, report the narrower check explicitly as partial verification), and strip temporary probes.
