# Competing Designs

Use when an interface or responsibility is costly to reverse and multiple credible shapes exist, or when an existing design only stays consistent through repeated review patches and workarounds. Skip for obvious local edits.

## Generate genuinely different shapes

- Keep the problem brief open to different interfaces (behavior, real callers, deciding constraints).
- Produce 2–3 options optimizing **different concerns** (e.g., minimal caller setup vs single policy owner vs explicit partial-failure/cancellation vs migration continuity vs narrow actor capabilities). Extra flags or renamed classes are not separate designs.
- Independent contexts reduce anchoring when available; sequential comparison is fine if labeled honestly.

## Compare on the same caller scenarios

Exercise every option against identical real caller paths (both common and hard failure cases—never compare one option's easy path against another's hard failure). Trace the parts that actually decide the pick (e.g., if two options place sorting in different owners, trace what breaks when a caller forgets).

| Dimension | Deciding question |
|---|---|
| Caller burden | What must callers know, construct, sequence, and recover from? |
| Cohesion & locality | Where does the next policy or provider change land? |
| Failure honesty | Are retries, partial success, cancellation, and cost explicit? |
| Verification | What can the test seam observe vs leave unproved? |
| Compatibility | Which consumers break and what bridges must stay? |
| Enforcement | Can packages, exports, or tests prevent bypasses? |
| Evolution | Serves named variation without speculative extension knobs? |

Reject designs that look "simpler" only by hiding real caller obligations or stuffing unrelated logic into a generic manager.

## Recommend with flip conditions

Pick one option with its decisive evidence and trade-off, state what unresolved constraint or evidence would flip the recommendation, and fold compatible ideas from rejected options into one coherent mental model instead of mechanically bolting them on. If prose reasoning cannot settle a consequential technical fork, name or run the smallest code probe, prototype, or business choice needed.
