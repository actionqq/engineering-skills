# Migration

Identify the last consumer of the old representation. Search direct calls, generated clients, stored data, queued messages and independently deployed readers where applicable. A private function with all callers in one build and an event name in yesterday's queue have different removal conditions.

## Coordinated change

When all callers move together, change them with the interface and remove the obsolete path in that unit. Check for surviving consumers and run the affected behavior on the new contract.

### Migrate Callers Then Delete Legacy APIs

- Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details

**When this applies:**
- No external users depend on backward compatibility
- The project can absorb coordinated breaking changes
- The new API is part of a simplification or refactor initiative

## Wide refactors

Use staged replacement only when a coordinated change cannot safely land together. In the following example a ticket is a unit in the plan. Use the project's existing planning and integration conventions.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch.

If batches cannot pass separately, treat them as parts of one integration unit. Identify what can be checked locally and which checks must wait for the combined change. Keep dependent work gated on that result. Include any consumers that can still see the old representation during rollout.

## Independent rollout

When old and new versions coexist, list the combinations that can actually meet. For example, deploy readers that accept both formats before enabling new writes. Verify old records against new readers and test rollback against records already written. If a rollback would lose data, define a recovery route before the irreversible step.

For backfills, state how to resume interrupted work and reconcile counts or invariants. Tie compatibility removal to evidence such as all consumers upgraded and old messages drained. Give the cleanup an owner and check. A date alone cannot prove the last reader has moved.
