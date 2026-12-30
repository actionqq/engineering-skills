# Should we adopt this change?

Start from the outcome the proposal promises to improve. Compare it with current behavior, including the option of keeping it. Check the accepted goal and [project tradeoffs](../../project-context/references/design-principles.md). If success itself is disputed, [clarify the measure](../../project-goals/SKILL.md) only as far as the decision requires.

## What observation could reverse the recommendation?

State a prediction and a plausible alternative explanation. Decide what result would favor each before running a comparison. A binding constraint can rule out a proposal without an experiment.

Use an existing incident, trace or representative sample when it [settles the question](../../principle-match-evidence/SKILL.md). Match the relevant version, inputs and environment. Run a new comparison only if the remaining uncertainty could reverse the choice or a fresh run is explicitly required.

For example, “retry all failed analyses” predicts more completed results. Split expired uploads, missing conversations and timeouts. The current service may already repair an expired upload once. A lost reply may hide a completed job. Count distinct successful user submissions and duplicate effects across attempts. A higher count of successful requests can hide more duplicate work.

## Choose the smallest discriminating check

Hold relevant inputs and outcome criteria constant. For performance, [check the workload and baseline](benchmark-checklist.md). For interaction or feasibility, use a [disposable probe](../../prototype/SKILL.md) only when needed and authorized. Prefer isolated replay. [Check prior effects](../../principle-safe-replay/SKILL.md) before any live retry. A simulated timeout can distinguish client policies while leaving the provider's actual behavior unknown.

## Decide within the evidence

Recommend adoption, a narrower application, rejection or deferral. Name the observation or constraint that decides it, the strongest remaining uncertainty and what could change the answer. If the evidence supports only one failure class, limit the recommendation to it. Do not reopen an approved implementation merely to run a study. Research alone grants no authority to modify the product or deploy it.
