# Reproduction and tracing

## Can the operation be repeated safely?

Before looping on a write or external call, use existing traces or replay a redacted request in isolation. Keep the boundary under investigation real where possible. A simulator can expose a client sending a second job, but cannot establish how the provider handles it.

Before repeating a live operation, [check prior effects and replay safety](../../seven-mode/principles/safe-replay.md). A timeout alone cannot tell you whether the provider accepted the job.

## Check the failure signal

Preserve failing inputs, version and environment before resetting state. A successful exit alone cannot prove the command produced the right file.

- The loop produces the failure mode the **user** described, not a different failure that happens to be nearby. Wrong bug = wrong fix.
- The failure is reproducible across multiple runs (or, for non-deterministic bugs, reproducible at a high enough rate to debug against).
- You have captured the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix actually addresses it.

Once it's red, shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running the loop after each cut, and keep only what's load-bearing for the failure.

Save the original for final verification. Stop reducing when cuts no longer distinguish causes or improve the regression test.

## Find the divergence

Locate similar working code in same codebase. What's different between working and broken? Compare versions, inputs, dependencies and effective settings.

When you need the origin of a bad value, trace back from the consumer.

- Where does bad value originate?
- What called this with bad value?
- Keep tracing up until you find the source

**Missing event** → follow one operation forward by identifier. Compare both sides of the suspect boundary. A successful enqueue proves little about consumption.

**Saved value reverts** → compare the write response, stored record and next read. A stale read and an incorrect stored value suggest different causes.

Prefer existing traces. Tie authorized probes to predictions, redact secrets and mark temporary changes. **Change one variable at a time.**

## Intermittent failures and regressions

**Race or flaky failure.** Record event order and failures per attempt. Wait for the actual condition you care about, not a guess about how long it takes. When ordering matters, use a controllable barrier. For a stale response, hold A, complete B, then release A and inspect the selected state. Reverse the schedule as a control. If instrumentation changes timing, prefer existing traces or repeat with the probe removed. A clean run alone cannot disprove a race.

**Slowdown.** Establish a baseline under comparable conditions. Narrow a known regression range on isolated revisions only with a reliable check. Confirm the suspected change explains the observed path.
