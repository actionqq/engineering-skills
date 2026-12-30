# Authoring

## Write executable guidance

Name the request, inputs, consequential choice and observable result. Give the model the missing decision criterion, reason and a case that flips it. For example, a replacement internal API with all callers in the same build can migrate in one change. An independently deployed client changes the removal condition.

- Independent user outcome → consider a separate entry.
- Repeated judgment → keep the deciding condition at the point of use. Share a principle when that prevents drift. Give it an explicit entry if a user can name it mid-task to reconsider one consequential choice without starting a broader workflow.
- Several related decisions → link the method directly where it changes the answer.
- Order matters → keep sequencing with the task that owns the outcome.

Use a short trigger and action for routing. Keep the reasoning and counterexample with the decision they change. Number steps when order affects the result. Preserve an upstream passage that already expresses the distinction well.

Weigh the extra lookup against the drift it prevents. A short example may be cheaper beside the decision than behind another index. Keep the main instructions usable without every branch. Remove duplicated defaults and resolve overlapping rules at their source.

## Match the form to the failure

Before writing guidance, classify the baseline failure. Check what the agent actually saw and did. Missing inputs or an unloaded reference call for fixing access or routing first. Use the patterns below when the agent had the information it needed.

| Baseline failure | Right form | Wrong form |
|---|---|---|
| Skips/violates a rule under pressure (knows better, does it anyway) | Prohibition + rationalization table + red flags | Soft guidance ("prefer...", "consider...") |
| Complies, but output has the wrong shape (bloated prompt, buried verdict, restated spec) | Positive recipe or contract: state what the output IS — its parts, in order | Prohibition list ("don't restate", "never narrate") |
| Omits a required element from something they already produce | Structural: REQUIRED field or slot in the template they fill in | Prose reminders near the template |
| Behavior should depend on a condition | Conditional keyed to an observable predicate ("if the brief exists, reference it") | Unconditional rule + exemption clauses |

Use the smallest change that fits the observed failure. A single recurring excuse can be answered beside the rule without adding a table. If a handoff buries the next action under a long history, show the desired opening with the current result, next action and blocking evidence. If it already has a result line but omits the tested revision, put the revision there. A generic instruction to be concise solves neither problem.

Express a real exception as its own conditional on an observable predicate. If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that's a yellow flag — if possible, reframe and explain the reasoning so that the model understands why the thing you're asking for is important. Keep binding requirements explicit.

Generalize the reason for a correction. Try another task with the same underlying decision and one where the opposite choice is right. If only the original example benefits, narrow the rule or keep the detail in the project.

## Control invocation

Allow discovery when a recognizable task benefits from the method without a separate decision to start it. Describe the specific request or symptom. Prefer explicit invocation for optional modes, coordination and durable maintenance. Check the target host's actual invocation controls. An explicit-only command may be unreachable to another Skill. Avoid mandatory chains.

For implicit discovery, test a natural positive request and a similar negative one. Think adjacent domains, ambiguous phrasing where a naive keyword match would trigger but shouldn't, and cases where the query touches on something the skill does but in a context where another tool is more appropriate. "Review this patch" differs from "apply this already reviewed patch." Check collisions with bundled commands, plugins and installed names before renaming or deploying.

## Package for the reader

Match the folder, metadata name and public documentation. Keep relative links inside the supported installation unit. A full collection can link directly to a sibling file. Reading its guidance must not depend on the host invoking an explicit-only command. Point to project sources for facts that can change. State the fallback for a missing tool. Preserve applicable attribution and avoid hidden side effects. Check the installed layout away from the source checkout.
