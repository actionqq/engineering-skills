# Design and Plan Review

Use to evaluate readiness and consistency of a design doc, proposal, spec, or implementation plan at its proper abstraction level (unambiguous and feasible for an implementer, not exhaustive code detail).

## Read the current whole

- Read the full target document, governing goals/decisions, and enough live code to verify feasibility—selected grep hits never equal a full document review.
- For a change review, inspect the delta and its surrounding obligations. For a complete re-review, read the entire current target, reconcile prior findings (`resolved`, `still present`, or `superseded` with evidence), and check whether edits introduced new contradictions or high-consequence defects—do not drill progressively deeper into reversible detail just to produce findings.

## Match scrutiny to decision maturity

- **Shape before detail (unsettled designs):** for a `draft` or `proposed` design touching costly-to-reverse boundaries, check the fundamental shape first—flag an unchallenged first-draft design when a concrete caller scenario proves a cleaner ownership or contract alternative, and flag untested technical assumptions that a cheap code probe or prototype should settle instead of more prose debate. On a settled or `accepted` direction, do not reopen the chosen shape unless new evidence invalidates its premise or the document only stays coherent through repeated patches and exceptions.
- **Builder-check filter (stop drilling):** once the shape is settled, report only gaps where a capable implementer would have to guess and a wrong guess would violate a contract, invariant, or cause material rework. Skip items explicitly marked `left to implementation`, single-module reversible details an implementer can safely choose (private helpers, local validation order, internal defaults), wording preferences, and risks requiring speculative future requirements.
- **Audit over-specification and bloat:** flag prewritten implementation detail or code transcripts, multi-round patch layers, duplicated sections, and review Q&A/debate logs left in the design body as items to delete, consolidate, or raise back to contract level—never prompt the author to pad prose around reversible detail.

## Stress-test decisions, flows, and plans

Check alignment with the goal, scenario completeness, acceptance clarity, internal consistency, feasibility, compatibility, and scope creep (do not demand empty sections from a generic template).

- **Design behavior:** trace preconditions, action, state transitions, side effects, and failure paths—identity/lifetime/ownership, terminal states, retries/idempotency/ordering/concurrency, partial success & compensation, auth/trust boundaries, old/new coexistence & rollback vs forward recovery, and whether acceptance rejects likely wrong implementations. ("Handle errors" fails when partial success is decisive; conversely, skip distributed machinery for purely local code.)
- **Implementation plans:** verify every task links to deliverables, concrete prerequisite release conditions, and final integrated acceptance. Flag dependency cycles, fake blockers, parallel shared-write conflicts, unowned integration checks, and claimed-ready prerequisites that contradict actual repo artifacts.

## Classify issues and status models accurately

- Audit the status model itself: decision state, delivery progress, and per-criterion verification must stay distinguishable. Flag conflated legacy `done` fields that mislead release/implementation decisions while respecting equivalent clear labels.
- Separate contradictions, missing consequential decisions, over-specification/bloat, unverified assumptions, and optional improvements. Verify discoverable code/doc facts before questioning the author; cite both sides of a conflict.
- State the triggering scenario, why the proposal fails it, and the smallest fix without rewriting governing ADRs or expanding scope (or recommend revisiting the shape when repeated patches are holding the design together). For PR inline comments, anchor only to real lines in the reviewed diff; put out-of-diff issues in the overall summary. Creating a report never authorizes external posting.
- Conclude cleanly: `ready to implement`, `ready after named conditions`, or `blocked`—an unresolved conflict with a governing requirement or missing consequential decision precludes `ready to implement`, and design review never equals stakeholder approval or runtime acceptance. When only reversible details or optional improvements remain, conclude `ready to implement` (`No findings in the checks performed` is a valid outcome).
