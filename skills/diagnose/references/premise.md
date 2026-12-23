# Attack the Premise

## Test a shared assumption

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

- Write the premise down: the one sentence every failed fix assumed.
- Test it before the next fix. Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are.
- If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.

Do not start the next fix before the premise is written down and tested.

This applies to another attempt that depends on the disputed premise. If the decisive observation is unavailable, explain the gap and continue independent investigation.

## When to reconsider the boundary

The following patterns warrant checking the design, regardless of the attempt count.

- Each fix reveals new shared state/coupling/problem in different place
- Fixes require "massive refactoring" to implement
- Each fix creates new symptoms elsewhere

Trace one example to the rule or shared state that connects the failures. Can the current owner enforce the rule? Would a local correction restore it? If a broader change is necessary, explain which interaction defeats the local fix and what decision is needed. Repeated failures alone neither prove an architectural defect nor authorize a redesign.
