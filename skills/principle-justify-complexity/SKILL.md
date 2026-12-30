---
name: principle-justify-complexity
description: "Compare a proposed abstraction, retry or fallback against a simpler way to address the same cost."
---

# Justify complexity

Read in full this session. Stay within the requested scope and format. If **Justify Complexity** shaped a decision, name it beside the choice and its evidence once. If specifically requested but inapplicable, explain why.

**What burden would disappear?** Before adding a shared abstraction, retry, compatibility path or enforcement step, name the failure or coordination cost today. Compare keeping it with the new states, owners and cleanup work.

- **Local guard.** A selection can legitimately be empty.
- **Shared transition.** Several handlers can invalidate the same selection and must update it together.

Similar spelling alone tells you little about ownership.
