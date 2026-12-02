# Design and Plan Review

Use to evaluate readiness and consistency of a design doc, proposal, spec, or implementation plan at its proper abstraction level (decision-complete and feasible, not every code detail).

## Read the current whole

- Read the full target document, governing goals/decisions, and enough live code to verify feasibility—selected grep hits never equal a full document review.
- For a change review, inspect the delta and its surrounding obligations. For a complete re-review, read the entire current target, reconcile prior findings (`resolved`, `still present`, or `superseded` with evidence), and hunt for newly introduced issues.

## Stress-test decisions, flows, and plans

Check alignment with the goal, scenario completeness, acceptance clarity, internal consistency, feasibility, compatibility, and scope creep (do not demand empty sections from a generic template).

- **Design behavior:** trace preconditions, action, state transitions, side effects, and failure paths—identity/lifetime/ownership, terminal states, retries/idempotency/ordering/concurrency, partial success & compensation, auth/trust boundaries, old/new coexistence & rollback vs forward recovery, and whether acceptance rejects likely wrong implementations. ("Handle errors" fails when partial success is decisive; conversely, skip distributed machinery for purely local code.)
- **Implementation plans:** verify every task links to deliverables, concrete prerequisite release conditions, and final integrated acceptance. Flag dependency cycles, fake blockers, parallel shared-write conflicts, unowned integration checks, and claimed-ready prerequisites that contradict actual repo artifacts.

## Classify issues and status models accurately

- Audit the status model itself: decision state, delivery progress, and per-criterion verification must stay distinguishable. Flag conflated legacy `done` fields that mislead release/implementation decisions while respecting equivalent clear labels.
- Separate contradictions, missing consequential decisions, unverified assumptions, and optional improvements. Verify discoverable code/doc facts before questioning the author; cite both sides of a conflict.
- State the triggering scenario, why the proposal fails it, and the smallest fix without rewriting governing ADRs or expanding scope. For PR inline comments, anchor only to real lines in the reviewed diff; put out-of-diff issues in the overall summary. Creating a report never authorizes external posting.
- Conclude cleanly: `ready to implement`, `ready after named conditions`, or `blocked`—an unresolved conflict with a governing requirement or missing consequential decision precludes `ready to implement`, and design review never equals stakeholder approval or runtime acceptance.
