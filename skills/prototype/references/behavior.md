# Behavior

## Which event order changes the result?

For a state model, start with a concrete fixture and expose the relevant state after each action. A table-driven script or small interactive page can suffice.

Choose scenarios that demonstrate the awkward cases, the ones hard to reason about on paper: the happy path, a tricky edge case, an attempt at something that should be illegal. Starting a walkthrough resets to a known initial state so the scenario runs the same way every time.

For example, can a late success undo cancellation? Compare completion followed by cancel with cancellation followed by the same completion event. Show which events were accepted, the resulting state and any external effect. If the UI disables an action, try the event directly in the model to see whether the rule survives outside the UI.

When many sequences are possible, start with the shortest pair that should give different outcomes. Expand only if more combinations could change the decision.

## What would disprove feasibility?

For a feasibility spike, keep the uncertain dependency real. If the question is whether a parser streams, exercise the target version on a representative stream and observe when the first output arrives. Mocking the parser would assume the answer. Stub unrelated services and use a scratch fixture for persistence.

Include a control that would expose a misleading success. A parser that emits only after input ends will pass on a short closed file. Hold the stream open and observe it again. If the real dependency is unavailable, state which part the simulation can establish and which decision remains open.
