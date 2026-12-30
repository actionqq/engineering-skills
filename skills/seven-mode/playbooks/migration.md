# Migration

**Find the last consumer.** Check which versions can interact and which inputs can outlive a release. A coordinated rollout can retire an old API while stored records or queued messages still require an old decoder.

- **Coordinated change** → move all callers, check the new path and remove obsolete internals within scope. A private rename with no remaining consumers needs no old-interface check.
- **Mixed versions** → identify which combinations can meet, including during rollback. [Check each transition](../../work-plan/references/migration.md#independent-rollout) within the authorized scope. For example, deploy compatible readers before new writers, then reconcile existing records.

**Before irreversible work**, establish recovery and resumption. Live data and deployments require appropriate authorization.

**Verify the required transitions.** Where old inputs remain supported, check a representative old input and a newly written one. Where conversion or draining is required, verify completion. Remove compatibility only when stored data, active consumers, pending messages and rollback obligations no longer require it. If rollout is outside scope, report the remaining conditions and stop.
