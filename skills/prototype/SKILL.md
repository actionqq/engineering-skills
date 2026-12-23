---
name: prototype
description: "Use for disposable interactive mockups, logic simulations or feasibility spikes to settle a specific engineering or interaction question."
---

# Prototype

Build a disposable artifact that lets someone answer a specific question. Name the decision and the observation that would change it. Use the smallest environment that preserves the behavior under investigation.

- Layout, content density or interaction → [Interface](references/interface.md).
- State transitions, algorithm behavior or technical feasibility → [Behavior](references/behavior.md).

For a mixed question, connect only the parts needed to observe the result. Keep the artifact isolated from production paths and use disposable data. Reuse project components when their real behavior matters. Avoid creating permanent routes, installing infrastructure or changing live services to demonstrate an idea.

Make the critical action easy to replay. For alternatives, keep the input constant and make switching cheap. Exercise the deciding path on the actual surface where possible. If the artifact could only be inspected statically, say what remains unobserved.

Deliver the runnable artifact, how to try it, what happened, and which decision the observation supports. Identify simulated parts and unresolved production constraints. Carry the decision into implementation only when that work is requested.
