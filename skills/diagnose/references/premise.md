# When to reconsider the boundary

The following patterns warrant checking the design, regardless of the attempt count.

- Each fix reveals new shared state/coupling/problem in different place
- Fixes require "massive refactoring" to implement
- Each fix creates new symptoms elsewhere

Trace one example to the rule or shared state that connects the failures. Can the current owner enforce the rule? Would a local correction restore it? If a broader change is necessary, explain which interaction defeats the local fix and what decision is needed. Repeated failures alone neither prove an architectural defect nor authorize a redesign.
