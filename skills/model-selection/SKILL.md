---
name: model-selection
description: "Recommend roles, reasoning effort and context reuse from user preferences and task risk. Advice only."
---

# Choose models and context

Choose only roles that change the outcome. A recommendation ends before dispatch.

When asked for advice, give the model, effort and session for each relevant role, with the reason for any split. Leave host settings and implementation untouched. Inside an authorized workflow, return the choice to the coordinator.

- **No preference** → start with the current model.
- **User-designated profile** → read the relevant role and apply matching overrides in order.
- **Explicit choice** → the user's choice takes priority over every profile value.

## What context should travel?

- **Design revision** → continue if the conversation is the only source for rejected alternatives or reasoning.
- **Implementation from an agreed design** → a fresh session can work from the contract, rationale and examples. Transfer local inputs missing from the commit.
- **Independent review** → fresh context with the original request, accepted decisions, target and raw evidence. Withhold earlier verdicts. A different model that has seen the verdict is still anchored.
- **Focused recheck** → reuse the review session and its findings when useful.
- **Repeated attempts on a failing assumption** → a fresh investigation can challenge it.

## Match effort to the question

Routine edits rarely need another reader. Concurrency invariants, numerical accuracy or a disputed boundary may justify deeper reasoning. When implementation quality and fidelity to the original goal can diverge, assign distinct review questions. Missing runtime evidence calls for an observation.

Preferences do not establish availability. Report an unavailable required choice. For an optional preference, disclose any authorized substitution. Never imply a switch or independent review took place without evidence.
