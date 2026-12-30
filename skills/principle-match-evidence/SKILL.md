---
name: principle-match-evidence
description: "Assess which claims a record supports, what changed since the run and which checks still matter."
---

# Match evidence to the claim

Read in full this session. Stay within the requested scope and format. If **Match Evidence** shaped a decision, name it beside the choice and its evidence once. If specifically requested but inapplicable, explain why.

**What can this observation establish?** A reachable control-flow trace can prove a defect. A test result supports only the path, inputs and environment it exercises. A serialized response from a controller test can establish the wire shape while the upstream service remains untested.

**Did the check actually run?** A successful build may have skipped tests or selected zero cases. Inspect the runner's actual selection, counts and skips when relying on it. A queued job still needs a terminal result before claiming completion. If an observation is surprising, check the target, timing and measurement path before attributing it to the product.

## Can you reuse a previous result?

Inspect the actual output or accessible run record. Match the executed path and relevant code, fixtures, configuration and dependencies. A commit alone misses local edits. An unrelated documentation change can leave evidence usable. A new fixture or changed adapter can invalidate it even on the same commit.

In a fresh session, use records supplied or readily available for this target. If none match, earlier execution is unknown. Assess what the current artifacts independently establish.

- Explicit rerun or applicable gate → honor it, including fresh runs where required. Leave blocked requirements open.
- Material doubt → run a focused check within scope if the result could change the decision.
- Shared change → expand only to other paths it puts in doubt.

Distinguish what you inspected, what you ran and what remains unverified. A missing run alone proves no defect. Stop when further execution would only repeat an established result.

## Did this change introduce the failure?

When attribution matters, compare the failing cases and diagnostics against a comparable baseline. Use existing records first. If the baseline is missing or the checks covered different inputs, leave attribution open unless other evidence settles it.

For example, a type check reports 45 errors before and after a change. One old error could have disappeared while a new one appeared. If the same check shows the same 45 errors individually, report no new type errors observed. The check still failed. A gate requiring a clean run stays blocked. A requirement of no new errors can be met.

## When another session will rely on the result

Point to an accessible run or include the relevant output in the existing handoff, plan or reply. Identify the tested revision including relevant local edits, the command or action, and any environment or coverage limits that change the conclusion. Omit secrets. A separate log is unnecessary.

> Example — CI run 482, pagination job at abc123, `mvn -DskipTests=false -Dtest=PageQueryTest test` — `Tests run: 12, Failures: 0, Errors: 0, Skipped: 0`. Covers empty and populated pages with a stub. Database behavior remains open.

If no record can travel, say which result the next reviewer cannot verify.
