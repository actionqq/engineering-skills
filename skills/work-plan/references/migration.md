# Migration

Identify the last reader of the old representation. A private function with all callers in one build and an event name in yesterday's queue have different removal conditions.

## What survives the release?

Decide separately which versions can interact and which older data can still reach a reader. Even with one coordinated release, a new reader may encounter historical reports without a JSON field. If those reports remain supported, the check needs one such record alongside a new report. If conversion is required instead, establish how to verify it before retiring the old reader.

## Coordinated change

When all callers can move in one build and no compatibility obligation remains, one unit can update the interface and its callers, check the new behavior and remove the obsolete path. Verify that no consumer still needs the old form.

Account for the guarantees in existing tests. Move behavioral checks to the new interface. Retire tests tied only to removed internals. For example, replacing a parser can make a helper-call assertion obsolete while a case distinguishing an empty string from a missing field still protects the contract.

## Wide refactors

Use staged replacement only when a coordinated change cannot safely land together. In the following example a ticket is a unit in the plan. Use the project's existing planning and integration conventions.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch.

If batches cannot pass separately, treat them as parts of one integration unit. Identify what can be checked locally and which checks must wait for the combined change. Keep dependent work gated on that result. Include any consumers that can still see the old representation during rollout.

## Independent rollout

When old and new versions coexist, list the combinations that can actually meet. For example, deploy readers that accept both formats before enabling new writes. Verify old records against new readers and test rollback against records already written. If a rollback would lose data, define a recovery route before the irreversible step.

For backfills, state how to resume interrupted work and reconcile counts or invariants. Tie compatibility removal to evidence such as all consumers upgraded and old messages drained. Give the cleanup an owner and check. A date alone cannot prove the last reader has moved.
