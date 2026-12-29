# Refactoring

1. **Name the friction.** Which change is difficult today? Which behavior must survive?
2. **Capture the baseline.** Use existing tests, representative outputs or a focused replay before moving code. Keep behavior changes separate unless authorized.
3. **Compare the same caller task.** For architectural changes, [compare ownership and interfaces](../../tech-design/references/codebase-design.md). Prefer removal when it eliminates the burden. Justify new machinery by showing what disappears from callers. Trace consumers of a changed interface. If deployed forms must coexist, follow the [migration sequence](migration.md) for that part.
4. **Move in verifiable units.** Compare observable results with the baseline. If a test breaks, identify the guarantee it protects before adjusting it.

**Finish** by showing which behavior held and where the original burden decreased.
