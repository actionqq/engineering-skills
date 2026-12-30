---
name: principle-safe-replay
description: "Decide whether an uncertain write, job or dispatch can safely be repeated."
---

# Safe replay

Read in full this session. Stay within the requested scope and format. If **Safe Replay** shaped a decision, name it beside the choice and its evidence once. If specifically requested but inapplicable, explain why.

A timeout can follow acceptance. Prefer existing traces or isolated replay. Before repeating a live write, dispatch or deployment, confirm authorization and check the original operation and its effects where permitted.

- **Accepted or partly applied** → follow the original operation. Reconcile what remains before resuming.
- **Confirmed no effect and no pending operation** → retry within scope if the cause has been addressed.
- **Outcome unknown** → retry only if the contract still guarantees safe replay. The original key with the same payload inside the deduplication window may qualify. A fresh key or an expired window can create a second job.

If replay is unsafe, leave the dependent result open and continue independent work. A successful response to a retry cannot establish that the effect occurred only once.
