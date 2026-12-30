# Evaluation

Scale the design to the change: skip full evals for mechanical fixes, and use only the controls that can change the merge decision. For a link repair, follow the link in the installed layout. For a change to a decision rule, replay the failure and a nearby case where the rule should stay out of the way. Use a broader comparison when the change affects many tasks or the result is uncertain.

## Audit instructions

For an audit or trimming request, follow the entry and relevant references for each Skill in scope.

### Classify each claim

Classify each individual claim, not just whole files, into *restates code or types*, *mechanically enforceable*, or *irreducible judgment call*.

- **Restatements and defaults.** Trim what the host or model already handles reliably. Keep a shortcut if the agent would otherwise discover a critical fact too late. Merge repeated guidance only where every intended reader can reach it before acting, including recipients of a partial handoff where supported.
- **Enforceable rules.** Check what types, APIs and tests actually prevent. A tool that only covers the same files or topic does not enforce the instruction. Verify each new check fails on a real violation. Trim only what the tool demonstrably enforces.
- **Judgment calls.** Ask what decision would change without the instruction. Preserve the reason, exception and a case that flips the answer.

Never delete an operational, runtime, or security rule based on a speculative sketch for code you did not inspect or edit. Keep operational, risk, and policy guardrails until real enforcing code exists and passes verification.

### Apply the distinction to a Skill

A link checker can catch a missing reference file while accepting a link to the wrong instructions. Keep the example that shows which branch to follow.

A plan can omit a helper signature that one implementer controls. Two bots implementing opposite sides of an interface may need that exact signature before starting.

If a useful rule adds work to unrelated tasks, narrow its trigger. Explain consequential cuts and what would be lost by trimming further. An audit can recommend keeping the text unchanged. When a rule's value remains uncertain and the decision matters, compare versions with and without that rule on the same task if authorized. Check which instructions each run actually loaded. Length alone cannot settle the decision.

## Locate the failure

Reconstruct the actual request, available context, loaded instructions, consequential action and observed result. Did the host select the wrong entry, did the model miss a reference, was the method wrong, or was a required input unavailable? Fix the earliest supported cause. If only the text is available, report a plausible failure path as a hypothesis.

For example, two instructions that require incompatible actions on the same input establish a conflict. A prediction that a model might skip a clear instruction needs a trial. Check what it actually read and did before blaming the wording. An upstream alternative alone is a reason to compare, not a reason to change.

## Compare on real work

Choose a representative task with an observable outcome and a nearby task where the extra method could interfere. Decide the acceptance evidence before seeing results. Use consented, sanitized examples and isolated workspaces.

Use what a user would type. No leakage of what's being measured. Pilot baseline once to rule out ceiling or floor effects before scaling up. If both versions already succeed, retain that result and consider whether the guidance adds value. If both lack a required input, address that gap before attributing failure to the Skill.

Distinguish three questions.

1. **Discovery.** With normal installation, does an ordinary request load the intended method? Check actual host traces where available. Include a request that should stay native and check explicit-only entries separately.
2. **Method.** Compare explicit use against a clean no-Skill baseline on identical inputs. For a revision, include the previous version when it changes the decision. Hold model, tools, permissions, starting state and prompt constant apart from the treatment. Keep candidate instructions, outputs and evaluator notes out of other runs.
3. **Outcome.** Verify artifacts and behavior against the same acceptance criteria. Judge blind where possible. Track regressions, user corrections, time and unnecessary work alongside correctness. Repeating the method's vocabulary earns no credit.

When testing shared guidance, compare identical wording inline and linked if the question is discoverability. Hold model selection constant until measuring it separately. Check that each supported entry still reaches the deciding example.

For a named principle, compare actual actions with the choice reported. Change the deciding fact and check whether the response changes. For example, a matching test record can justify reuse, while the same record from before an assertion was added cannot establish that the new assertion failed. A citation alone proves neither reading nor compliance.

Use direct checks when they settle the question. For subjective comparisons, hide the source of each answer and apply the same criteria. When a close choice depends on a judge's preference, check for bias. For pairwise judging, swap A/B order across two passes (count order flips as ties) to cancel position bias, and check whether winners are simply longer (verbosity bias).

Repeat close comparisons when variability matters. If results conflict, narrow the trigger or remove one suspected rule and retest. Report sample size, limits and unresolved differences. Do not infer universal benefit or harm from one task or from static validation.
