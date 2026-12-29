---
name: prototype
description: "Use a disposable UI, logic simulation or feasibility spike to answer a specific design or engineering question."
---

# Prototype

What observation would change the decision? Build a disposable artifact in the smallest environment that preserves that behavior.

- Layout, density or interaction → [Interface](references/interface.md).
- State transitions, algorithm behavior or technical feasibility → [Behavior](references/behavior.md).
- Mixed question → connect only the parts needed to observe the result.

## What has to be real?

**Isolate the experiment.** Reuse project components where their behavior matters. Use disposable data. Keep the artifact off production paths. Avoid permanent routes, new infrastructure and live service changes.

**Replay the critical action.** Hold the input constant across alternatives and make switching cheap. Exercise the deciding path on the actual surface where possible. If limited to static inspection, say what remains unobserved.

**Return the result.** Deliver the runnable artifact, how to try it, what happened and which decision it supports. Identify simulations and unresolved production constraints. Carry the decision into implementation only when requested.
