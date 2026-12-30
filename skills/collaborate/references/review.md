# Combine independent findings

Reviewers may disagree on the remedy even when they have identified the same failure. Verify the claim before deciding how to fix it.

## Give reviewers the same target

Provide the original request, accepted decisions, base, actual revision and relevant local inputs where available. Flag inaccessible requirements so reviewers can limit their conclusions. Independent reviewers can examine the whole target or cover different risks. Share raw run output, its scope and known gaps when available. Withhold other verdicts and proposed remedies until initial judgments are in. A review alone is read-only. Isolate any authorized probes.

Include the reporting requirement in each brief. Within its assigned scope, each reviewer lists every issue it can prove, not only the first. Return evidence for each and flag any unexamined areas.

Give reviewers the relevant source locations.

- **Full code review** → cover standards and intended behavior separately across the assignments.
- **Focused question** → follow the rules and effects that can change the assigned verdict.
- **Rule violation** → request the applicable provision, exceptions and conflicting code. A recommendation alone cannot establish a violation.
- **Design** → show a concrete example where the proposed contract permits incompatible results or misses the stated goal.

For a review focused on reproducing failures, the following brief works in an isolated, authorized environment.

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. No findings is a valid result.

## Verify before grouping

Check each claim against the same snapshot. Inspect the reproduction inputs, command and output. Repeat it only when required or when a material uncertainty remains and execution is authorized. Keep a finding when the output shows the failure and the failure breaks the intent. A contract or control-flow trace can also prove a defect. If the evidence is inconclusive, state what would settle it. Distinguish an unexamined area from one checked without findings.

For example, two reviewers propose a lock. A third shows the existing idempotency key already covers concurrent calls, but retries after a timeout generate a fresh key. Check both paths against their evidence. Keep the retry finding even if only one reviewer identified it. Judge the proposed lock separately.

Resolve disagreements using evidence. Lead with the verdict and report each root cause once, preserving distinct consequences, the strongest supported impact and gaps in the requested scope. Keep requested item IDs traceable. Omit reviewer-by-reviewer recaps unless requested.
