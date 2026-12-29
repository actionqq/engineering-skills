# Test design

Name the observable promise and an incorrect implementation that could survive the current checks. Choose the narrowest surface where that mistake is visible. Compare the expected outcome with an independent source such as an accepted example, a known solution or the effect received by another system.

A design or review can identify the decisive observation without running it. For a one-time migration, decoding representative old records may settle acceptance without a permanent harness.

## Where does the mistake become observable?

Trace the first point where a broken implementation differs from a correct one. Observe it through the nearest caller that can expose the consequence. Leave unrelated dependencies out. If substituting a dependency would supply the very answer under investigation, move the observation across that boundary.

**Across connections.** After a launch times out, a client reconnects to look up the original job. An assertion that the old connection launched once misses a second launch on the new connection. Inspect operations across both connections and distinguish launch from lookup. A stub can prove the client's decision. Only an appropriate integration check can establish how the remote system interprets those operations.

## Can the test produce a misleading pass?

**Mock drift.** When a dependency’s return value, error or write matters, check the substitute against that version’s source, contract, recorded response or contract test. A mock that always returns an empty list can hide a crash when the real query returns a page with null data. Model the relevant distinction without rebuilding the entire dependency.

**Mutable expectations.** Where did the expected result come from? If the implementation can mutate the input, comparing its return value to that same object after the call can conceal an overwrite. Preserve an independent expected value.

## Which inputs distinguish the behavior?

**Example or decision table.** Use one counterexample when it distinguishes the behavior, such as a stale running event arriving after failure for the same attempt. Include a new attempt only if the rule actually changes there. Enumerate a small finite decision table when boundaries interact.

**Generated inputs.** Consider generation when combinations are large, valid cases are cheap to construct and a stable relation rules out realistic mistakes. Name the domain, preconditions and independent oracle.

**Weak properties.** For a metric defined over paired labels and scores, permuting pairs should preserve the result within its numerical tolerance. Check a known value as well. A constant function also survives permutation. A round trip can hide matching defects in both directions.

**Event order.** If one sequence exposes the fault, replay it directly. When interacting transitions leave important combinations uncovered and a simpler model can predict the outcome, consider generating legal action sequences. Compare externally visible state with the model. Prefer an existing harness. Retain enough input or seed information to replay a failure and reduce it to the smallest useful case.

## What must a real interaction prove?

Choose a user goal, starting state and outcome. Follow the real controls through the point where failure matters.

- Persistence → reopen the item. A success message alone can hide a lost write.
- Clipping or overflow → try the longest supported label at the relevant viewport. Rendering the menu alone cannot establish access to that action.

Vary the condition that could change the answer, such as a permission, empty result or interrupted request. For exploratory use, follow a surprising result to a short reproducible path with expected and observed outcomes. Stop at the requested scope. Keep simulated data and live observations distinct.

Use an authorized environment and disposable records. Respect login and data access boundaries. Track and clean up only your own test data where permitted and confirm cleanup. If access is missing, report the exact interaction still open. For optional browser automation, weigh repeated protection against upkeep.
