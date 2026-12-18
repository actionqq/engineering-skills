# Independent Review and Synthesis

Use when independence is required or distinct review axes justify isolated contexts. Separate headings inside one conversation are not independence.

## Build a neutral review packet

- Pass only: objective, exact snapshot/revision, governing requirements/standards, raw artifacts (including fresh raw CI/test output when available), environment limits, and expected output format.
- Strip author reasoning, suspected answers, prior proposed findings, and desired verdicts unless auditing those claims is the assignment.
- Verify real context isolation: a child inheriting the full author conversation is not independent. Use fresh isolated contexts when available and authorized; otherwise run a single-context review and state that limit honestly.

## Split axes and synthesize evidence (not votes)

- Separate **Standards** from **Spec / Requirements** when both warrant focused checks, while keeping correctness/regression analysis (code can satisfy documented rules and still be broken). Give reviewers the same snapshot, clear non-overlapping roles, read-only permissions, and independent initial judgment.
- Validate every proposed finding against current code/docs before keeping it—majority agreement does not prove correctness, and a lone minority finding can be critical.
- Deduplicate, keep exact locations and evidence, resolve conflicting interpretations by checking source rather than averaging verdicts, and rank by consequence without burying top defects under rigid columns.
- On post-review edits, recheck affected findings (or reread the whole target for a complete re-review). Label the process honestly as `author self-check`, `single-context review`, or `independent review`.
